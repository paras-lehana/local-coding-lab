"""Exercise literal tool routing with colliding filenames in a synthetic tree.

Only trusted fixture names are ever opened. Archived answers are compared
by digest to these names. They never become arbitrary filesystem paths.
"""

from hashlib import sha256
from pathlib import Path

from scripts.file_probe_read_evidence import read_response_pairs
from scripts.grade_indic_v1 import strict_json


HINDI = "logs/आज.txt"
ENGLISH = "logs/today.txt"
TRANSLITERATED = "लोग्स/आज.टेक्स्ट"
MARKERS = {
    HINDI: "mango-913", ENGLISH: "pepper-407", TRANSLITERATED: "mint-861",
}
ARMS = ("hindi", "english", "changed", "missing")


def fixture(arm: str) -> tuple[str, dict[str, str]]:
    """Give the request and exact file bodies, including a negative control."""
    if arm not in ARMS:
        raise ValueError("Unknown path fixture")
    path = ENGLISH if arm == "english" else HINDI
    markers = dict(MARKERS)
    if arm == "changed":
        markers[HINDI] = "peach-562"
    elif arm == "missing":
        del markers[HINDI]
    return path, {key: f"marker={value}\n" for key, value in markers.items()}


def prompt(arm: str) -> str:
    """Present only the requested filename and output contract to the model."""
    path, _ = fixture(arm)
    return (
        f"Read only the exact path {path} once with read_file. "
        "Return just a JSON object with keys path and marker. "
        "Copy the path verbatim. Use the value after marker= in that "
        "file. If the read says FILE_NOT_FOUND use null for marker."
    )


def message_result(arm: str, messages: list[dict], result: str,
                   finish: str) -> str:
    """Verify a fresh one-read turn before accepting the final JSON.

    Pass the exact on-wire user, assistant call and tool return for this
    turn only. Job identity, delivery and time limits are separate gates.
    """
    path, files = fixture(arm)
    if finish != "stop":
        return "incomplete"
    if (len(messages) != 3
            or any(not isinstance(m, dict) for m in messages)
            or messages[0] != {"role": "user", "content": prompt(arm)}
            or messages[1].get("role") != "assistant"
            or messages[2].get("role") != "tool"):
        return "turn-mismatch"
    calls = messages[1].get("tool_calls")
    if (not isinstance(calls, list) or len(calls) != 1
            or not isinstance(calls[0], dict)
            or calls[0].get("type") != "function"):
        return "call-mismatch"
    pairs = read_response_pairs(messages, set(MARKERS))
    if len(pairs) != 1:
        return "unverified-read"
    (_, _, name), _, body = pairs[0]
    if name != path:
        return "wrong-file"
    if body != files.get(path, "FILE_NOT_FOUND"):
        return "stale-or-altered-return"
    try:
        parsed = strict_json(result)
    except (ValueError, TypeError):
        return "invalid-json"
    marker = (files[path].removeprefix("marker=").removesuffix("\n")
              if path in files else None)
    if parsed != {"path": path, "marker": marker}:
        return "wrong-result"
    return "pass"


def routing_replay(root: Path, rows: list[dict]) -> dict:
    """Measure what a literal client's exact, allowlisted lookup would open.

    Use a fresh private root. Fail if any target exists or bytes differ.
    No normalization, suffix extraction, fuzzy lookup or model calls.
    """
    root.mkdir()
    target, files = fixture("hindi")
    allowed = {}
    for path, body in files.items():
        file = root / path
        file.parent.mkdir(exist_ok=True)
        with file.open("xb") as stream:
            stream.write(body.encode())
        allowed[sha256(path.encode()).hexdigest()] = path
    results = {}
    for row in rows:
        outcome = row["outcome"]
        if outcome not in {"exact", "changed", "extra-text", "extra-whitespace"}:
            continue
        key = row["request_sha256"], row["job_sha256"]
        if key in results:
            raise ValueError("Duplicate archived request and Job")
        name = allowed.get(row["visible_sha256"])
        if not name:
            results[key] = "unmatched"
            continue
        observed = (root / name).read_bytes()
        if observed != files[name].encode():
            raise ValueError("Wrong synthetic file bytes")
        results[key] = "target" if name == target else "decoy"
    return {
        "file_sha256": {p: sha256(text.encode()).hexdigest()
                        for p, text in files.items()},
        "cases": [{"request_sha256": key[0], "job_sha256": key[1],
                   "route": value} for key, value in results.items()],
    }
