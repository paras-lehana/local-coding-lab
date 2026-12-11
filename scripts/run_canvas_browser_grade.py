"""Run the sealed Canvas browser checks in Linux bubblewrap."""
import argparse
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from run_isolated import base_command, bounded

ROOT = Path(__file__).resolve().parents[1]
ORACLE = ROOT / "benchmarks/checks/verify_canvas_navigator_fixture.py"
KEYS = {"initial": "ArrowRight", "changed-rule": "d"}
WORK = Path("/work")
WORK_ORACLE = WORK / "benchmarks/checks" / ORACLE.name


def sha(path):
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


def prepared_files(folder, oracle):
    expected = {"manifest.json", "index.html", "navigator.js"}
    if {path.name for path in folder.iterdir()} != expected:
        raise ValueError("Expected just the manifest and two sealed Canvas inputs")
    files = {name: folder / name for name in expected}
    if any(path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size > 100_000
           for path in files.values()):
        raise ValueError("Prepared inputs must be small physical files")
    raw_manifest = files["manifest.json"].read_bytes()
    manifest = json.loads(raw_manifest)
    if (manifest["schema_version"] != 1 or manifest["browser_execution"] != "pending"
            or KEYS.get(manifest["phase"]) != manifest["active_east_key"]
            or manifest["browser_oracle_sha256"] != sha(oracle)
            or manifest["assets_sha256"] != {name: sha(files[name]) for name in expected - {"manifest.json"}}):
        raise ValueError("Prepared input hashes, phase or oracle differ from the seal")
    return files, manifest, sha256(raw_manifest).hexdigest()


def isolated_worker(outside, *, probe_runtime=False):
    for name, original in zip(("net", "pid", "mnt"), outside, strict=True):
        if os.readlink(f"/proc/self/ns/{name}") == original:
            raise ValueError(f"Browser worker shares the outer {name} namespace")
    if any(Path(path).exists() for path in ("/home", "/mnt", "/root", "/run")):
        raise ValueError("Unexpected host directory in browser namespace")
    if (set(os.environ) - {"PATH", "HOME", "PWD", "LC_CTYPE", "LD_LIBRARY_PATH"}
            or os.environ.get("LD_LIBRARY_PATH") not in {None, "/grader-libs"}):
        raise ValueError("Browser worker environment exceeds its allowlist")
    sys.path[:0] = ["/grader-packages", str(WORK_ORACLE.parent)]
    from playwright.sync_api import sync_playwright
    from verify_canvas_navigator_fixture import CSP, ORIGIN, check

    files, manifest, manifest_pin = prepared_files(WORK / "inputs", WORK_ORACLE)
    browser_path = "/grader-browser/chrome-headless-shell"
    if probe_runtime:
        from importlib.metadata import version
        observed = subprocess.run([browser_path, "--version"], capture_output=True, text=True,
                                  timeout=10, check=True)
        print(json.dumps({"manifest_sha256": manifest_pin, "browser_version": observed.stdout.strip(),
                          "playwright_version": version("playwright"), "greenlet_version": version("greenlet")}))
        return
    page_bytes = files["index.html"].read_bytes()
    script_bytes = files["navigator.js"].read_bytes()
    if manifest["assets_sha256"] != {
        "index.html": sha256(page_bytes).hexdigest(),
        "navigator.js": sha256(script_bytes).hexdigest(),
    }:
        raise ValueError("Canvas input changed while the browser worker loaded it")

    def serve_fixture(route):
        url = route.request.url
        if url == ORIGIN + "/":
            route.fulfill(body=page_bytes, content_type="text/html; charset=utf-8",
                          headers={"Content-Security-Policy": CSP})
        elif url == ORIGIN + "/src/navigator.js":
            route.fulfill(body=script_bytes, content_type="text/javascript; charset=utf-8")
        else:
            route.abort()

    os.environ["DEBUG"] = "pw:browser"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path=browser_path,
            headless=True, chromium_sandbox=True, args=["--disable-gpu", "--enable-logging=stderr"],
            timeout=15000,
        )
        try:
            with browser.new_context(viewport={"width": 390, "height": 844},
                                     service_workers="block", reduced_motion="reduce") as context:
                context.route("**/*", serve_fixture)
                page = context.new_page()
                page.set_default_timeout(5000)
                checks = check(page, manifest["phase"], manifest["active_east_key"])
                print(json.dumps({"browser_version": browser.version, "checks": checks,
                                  "manifest_sha256": manifest_pin}))
        finally:
            browser.close()


def main():
    if len(sys.argv) in {5, 6} and sys.argv[1] == "--namespace-worker":
        if sys.platform != "linux":
            raise SystemExit("Canvas candidate worker requires Linux namespaces")
        if sys.argv[5:] not in ([], ["probe-runtime"]):
            raise SystemExit("Unknown browser worker option")
        isolated_worker(sys.argv[2:5], probe_runtime=len(sys.argv) == 6)
        return 0
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prepared", type=Path, help="Prepared grade directory under local-data")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--site-packages", type=Path, required=True,
                        help="Dedicated Linux Playwright Python package directory")
    parser.add_argument("--browser", type=Path, required=True, help="Pinned Linux chrome-headless-shell executable")
    parser.add_argument("--browser-sha256", required=True)
    parser.add_argument("--library-dir", type=Path, help="Optional dedicated, verified browser library directory")
    parser.add_argument("--probe-runtime", action="store_true", help="Check runtime versions inside the namespace")
    args = parser.parse_args()
    if sys.platform != "linux" or not shutil.which("bwrap"):
        parser.error("Canvas candidate grading requires Linux bubblewrap and Chromium sandboxing")
    prepared = args.prepared.resolve(strict=True)
    output = args.output.parent.resolve(strict=True) / args.output.name
    local = ROOT / "local-data"
    if not prepared.is_relative_to(local) or not output.is_relative_to(local):
        parser.error("Input and output must be within local-data")
    if output.exists() or output.is_symlink():
        parser.error("Use a new path for browser evidence")
    browser = args.browser.resolve(strict=True)
    site = args.site_packages.resolve(strict=True)
    if (browser.name != "chrome-headless-shell" or not browser.is_file()
            or sha(browser) != args.browser_sha256
            or site.name != "site-packages" or not (site / "playwright/driver/node").is_file()):
        parser.error("Expected a pinned headless shell and the dedicated Linux Playwright packages")
    try:
        inputs, manifest, manifest_pin = prepared_files(prepared, ORACLE)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    command = base_command([])
    if args.library_dir:
        libraries = args.library_dir.resolve(strict=True)
        if not libraries.is_dir():
            parser.error("The browser library directory must be a directory")
        command += ["--ro-bind", str(libraries), "/grader-libs",
                    "--setenv", "LD_LIBRARY_PATH", "/grader-libs"]
    for name, path in sorted(inputs.items()):
        command += ["--ro-bind", str(path), f"/work/inputs/{name}"]
    command += [
        "--ro-bind", str(ORACLE), str(WORK_ORACLE),
        "--ro-bind", str(browser.parent), "/grader-browser",
        "--ro-bind", str(site), "/grader-packages",
        "--ro-bind", str(Path(__file__).resolve()), "/work/run_canvas_browser_grade.py",
        "--ro-bind", str(Path(__file__).with_name("run_isolated.py")), "/work/run_isolated.py",
        "/usr/bin/python3", "-B", "-S", "/work/run_canvas_browser_grade.py", "--namespace-worker",
        *(os.readlink(f"/proc/self/ns/{name}") for name in ("net", "pid", "mnt")),
    ]
    if args.probe_runtime:
        command.append("probe-runtime")
    # Chromium reserves large virtual ranges. The inherited wall and CPU limits
    # remain active. The per-UID task limit includes work outside the namespace.
    run = bounded(command, address_space_mib=4 * 1024**2, cpu_seconds=30, wall_seconds=60,
                  descriptors=256, processes=192)
    checks = None
    runtime_probe = None
    if run["status"] == "exited" and run["returncode"] == 0:
        try:
            observed = json.loads(run["stdout"])
            if observed["manifest_sha256"] == manifest_pin:
                if args.probe_runtime:
                    runtime_probe = observed
                else:
                    behaviors = observed["checks"]
                    if (isinstance(behaviors, dict) and len(behaviors) == 10
                            and all(type(value) is bool for value in behaviors.values())):
                        checks = observed
        except (KeyError, TypeError, ValueError):
            pass
    result = {"manifest_sha256": manifest_pin, "assets_sha256": manifest["assets_sha256"],
              "browser_executable_sha256": args.browser_sha256, "phase": manifest["phase"],
              "private_browser_libraries": bool(args.library_dir),
              "runtime_probe": runtime_probe,
              "browser_observations": checks, "run": run}
    with output.open("x", encoding="utf-8") as target:
        json.dump(result, target, indent=2)
        target.write("\n")
    print(json.dumps(result, indent=2))
    return 0 if runtime_probe or (checks and all(checks["checks"].values())) else 1


if __name__ == "__main__":
    sys.exit(main())
