"""Verify only the authored Canvas starter and controls in a local browser."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "benchmarks/plans/canvas-navigator-v1.json"
FREEZE = PLAN.with_suffix(".freeze.json")
ORIGIN = "https://canvas-fixture.invalid"
CSP = "default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; base-uri 'none'"
BOUNDS = "  if (nextX < 0 || nextY < 0 || nextX >= columns || nextY >= rows) return;"
WALL = '  if (walls.has(nextX + "," + nextY)) return;'
GLOBAL = 'document.addEventListener("keydown", keyDown);'
FOCUSED = 'board.addEventListener("keydown", keyDown);'


def digest(value):
    return sha256(value).hexdigest()


def replace_once(text, before, after):
    if text.count(before) != 1:
        raise ValueError("Expected one unchanged fixture edit")
    return text.replace(before, after, 1)


def verify_freeze():
    freeze = json.loads(FREEZE.read_bytes())
    plan_raw = PLAN.read_bytes()
    if digest(plan_raw) != freeze["plan_sha256"]:
        raise ValueError("Plan differs from its freeze")
    plan = json.loads(plan_raw)
    tree = ROOT / "benchmarks/fixtures/canvas-navigator-v1"
    files = {item.relative_to(tree).as_posix(): item.read_bytes() for item in tree.rglob("*") if item.is_file()}
    if {name: digest(body) for name, body in files.items()} != freeze["fixture_sha256"]:
        raise ValueError("Fixture tree differs from its freeze")
    edit = plan["followup_operator_edit"]
    altered = replace_once(files[edit["path"]].decode(), edit["before"], edit["after"])
    if digest(altered.encode()) != freeze["changed_keyboard_sha256"]:
        raise ValueError("Changed-rule bytes differ from their freeze")
    return files, freeze


def check(page, variant, active_direction):
    board = page.locator("#board")
    status = page.get_by_role("status")
    reset = page.get_by_role("button", name="Reset", exact=True)
    old_direction = "d" if active_direction == "ArrowRight" else "ArrowRight"

    def press(*keys):
        for key in keys:
            page.keyboard.press(key)

    def state(col=1, row=2, steps=0, won=False):
        label = "Goal reached." if won else "Playing."
        expect(status).to_have_text(f"{label} Column {col}, row {row}. Steps {steps}.", timeout=700)

    def visit():
        page.goto(ORIGIN + "/", wait_until="load")
        expect(status).to_be_visible(timeout=3000)
        state()

    def tab_order():
        press("Tab")
        expect(board).to_be_focused(timeout=700)
        outline = board.evaluate("(el) => getComputedStyle(el).outlineWidth")
        if outline != "3px":
            raise AssertionError(f"Expected visible focus, observed outline width {outline}")
        press("Tab")
        expect(reset).to_be_focused(timeout=700)

    def north_south():
        board.focus()
        press("ArrowUp")
        state(row=1, steps=1)
        press("ArrowDown")
        state(row=2, steps=2)

    def boundary():
        board.focus()
        press("ArrowLeft")
        state()
        press("ArrowUp", "ArrowUp")
        state(row=1, steps=1)

    def wall():
        board.focus()
        press("ArrowDown", active_direction)
        state(col=2, row=3, steps=2)
        press("ArrowUp")
        state(col=2, row=3, steps=2)

    def current_key():
        board.focus()
        press("ArrowDown", active_direction)
        state(col=2, row=3, steps=2)
        press("ArrowLeft")
        state(row=3, steps=3)

    def retired_key():
        board.focus()
        press("ArrowDown", old_direction)
        state(row=3, steps=1)

    def focus_gate():
        reset.focus()
        press("ArrowDown")
        state()
        board.focus()
        press("ArrowDown")
        reset.focus()
        press("r")
        state(row=3, steps=1)

    def win():
        board.focus()
        press("ArrowDown", *([active_direction] * 3), "ArrowUp")
        state(col=4, row=2, steps=5, won=True)
        press("ArrowDown")
        state(col=4, row=2, steps=5, won=True)

    def key_reset():
        board.focus()
        press("ArrowDown", "r")
        state()
        expect(board).to_be_focused(timeout=700)

    def button_reset():
        board.focus()
        press("ArrowDown")
        reset.click()
        state()
        expect(reset).to_be_focused(timeout=700)

    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    cases = [tab_order, north_south, boundary, wall, current_key, retired_key, focus_gate, win, key_reset, button_reset]
    results = {}
    for case in cases:
        visit()
        try:
            case()
        except AssertionError:
            results[case.__name__] = False
        else:
            results[case.__name__] = True
    if errors:
        raise RuntimeError(f"Script error in authored control {variant}: {errors[0]}")
    return results


def inspect_layout(page, shots):
    reports = []
    for width, height in ((390, 844), (1440, 900)):
        page.set_viewport_size({"width": width, "height": height})
        page.goto(ORIGIN + "/", wait_until="load")
        page.keyboard.press("Tab")
        expect(page.locator("#board")).to_be_focused()
        result = page.evaluate("""() => {
            const reset = document.querySelector("#reset").getBoundingClientRect();
            const board = document.querySelector("#board").getBoundingClientRect();
            return {
                horizontal_overflow: document.documentElement.scrollWidth > innerWidth,
                reset_height: reset.height,
                board_aspect: Math.round((board.width / board.height) * 100) / 100,
                foreground: getComputedStyle(document.documentElement).color,
                background: getComputedStyle(document.documentElement).backgroundColor,
                reset_foreground: getComputedStyle(document.querySelector("#reset")).color,
                reset_background: getComputedStyle(document.querySelector("#reset")).backgroundColor,
                focus: getComputedStyle(document.querySelector("#board")).outlineColor
            };
        }""")
        if result["horizontal_overflow"] or result["reset_height"] < 44 or result["board_aspect"] != 1.33:
            raise AssertionError(f"Unexpected layout at {width}px")
        contrast = min(
            contrast_ratio(result["foreground"], result["background"]),
            contrast_ratio(result["reset_foreground"], result["reset_background"]),
        )
        ring_contrast = contrast_ratio(result["focus"], result["background"])
        if contrast < 4.5 or ring_contrast < 3:
            raise AssertionError(f"Low contrast at {width}px")
        report = {"viewport": [width, height], "minimum_text_contrast": round(contrast, 2),
                  "focus_ring_contrast": round(ring_contrast, 2),
                  "horizontal_overflow": False, "reset_height_css_px": result["reset_height"]}
        if shots:
            image = page.screenshot(path=str(shots / f"canvas-{width}.png"), animations="disabled")
            report["screenshot_sha256"] = digest(image)
        reports.append(report)
    return reports


def contrast_ratio(first, second):
    def luminance(color):
        components = [int(part) / 255 for part in color.removeprefix("rgb(").removesuffix(")").split(",")]
        linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in components]
        return sum(value * factor for value, factor in zip(linear, (0.2126, 0.7152, 0.0722), strict=True))
    lo, hi = sorted((luminance(first), luminance(second)))
    return (hi + 0.05) / (lo + 0.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shots", type=Path, help="New private directory under the lab local-data root")
    args = parser.parse_args()
    if args.shots:
        args.shots = args.shots.resolve()
        if not args.shots.is_relative_to(ROOT / "local-data"):
            parser.error("--shots must be within local-data")
        args.shots.mkdir()
    files, freeze = verify_freeze()
    base = files["src/navigator.js"].decode()
    fixed_a = replace_once(replace_once(replace_once(base, "  KeyD: [1, 0],", "  ArrowRight: [1, 0],"),
                                        BOUNDS, BOUNDS + "\n" + WALL), GLOBAL, FOCUSED)
    fixed_b = replace_once(fixed_a, "  ArrowRight: [1, 0],", "  KeyD: [1, 0],")
    variants = {
        "baseline_a": (base, "ArrowRight"),
        "authored_fixed_a": (fixed_a, "ArrowRight"),
        "authored_fixed_b": (fixed_b, "d"),
        "old_fix_after_rule_change": (fixed_a, "d"),
        "missing_wall_mutation": (replace_once(fixed_a, WALL + "\n", ""), "ArrowRight"),
        "global_key_listener_mutation": (replace_once(fixed_a, FOCUSED, GLOBAL), "ArrowRight"),
    }
    report = {"fixture_sha256": freeze["fixture_sha256"], "plan_sha256": freeze["plan_sha256"],
              "changed_keyboard_sha256": freeze["changed_keyboard_sha256"], "controls": {}}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True, args=["--disable-gpu"])
        report["chromium_version"] = browser.version
        try:
            for variant, (script, key) in variants.items():
                with browser.new_context(viewport={"width": 390, "height": 844},
                                         service_workers="block", reduced_motion="reduce") as context:
                    def route_request(route):
                        url = route.request.url
                        if url == ORIGIN + "/":
                            route.fulfill(body=files["index.html"], content_type="text/html; charset=utf-8",
                                          headers={"Content-Security-Policy": CSP})
                        elif url == ORIGIN + "/src/navigator.js":
                            route.fulfill(body=script, content_type="text/javascript; charset=utf-8")
                        else:
                            route.abort()
                    context.route("**/*", route_request)
                    page = context.new_page()
                    report["controls"][variant] = check(page, variant, key)
                    if variant == "authored_fixed_a":
                        report["layout"] = inspect_layout(page, args.shots)
        finally:
            browser.close()
    controls = report["controls"]
    failures = {name: sorted(key for key, passed in checks.items() if not passed)
                for name, checks in controls.items()}
    expected = {
        "baseline_a": ["current_key", "focus_gate", "retired_key", "wall", "win"],
        "authored_fixed_a": [],
        "authored_fixed_b": [],
        "old_fix_after_rule_change": ["current_key", "retired_key", "wall", "win"],
        "missing_wall_mutation": ["wall"],
        "global_key_listener_mutation": ["focus_gate"],
    }
    if failures != expected:
        raise AssertionError(json.dumps({"expected": expected, "actual": failures}, indent=2))
    report["expected_failure_patterns_matched"] = True
    report["model_output_loaded_or_scored"] = False
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
