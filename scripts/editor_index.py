"""Synthetic revision markers for a previously read policy index."""
from scripts import editor_relocation as lab
from scripts.continue_linked_rules import INDEX, require

ORDERS = {
    "first": ("original", "overwrite", "recreate", "delete", "new-chat", "restore"),
    "second": ("original", "recreate", "overwrite", "delete", "new-chat", "restore"),
}
QUESTION = "Read docs/rules/index.md again and report its revision. Do not edit any file."


def sources(state):
    require(state in ORDERS["first"], "unknown mutation")
    data = lab.Trial("withdrawn", True).files(0)
    if state in ("delete", "new-chat"):
        return data
    rule = ("There is no current policy entry." if state in ("overwrite", "restore")
            else "Current policy: [active](current.md).")
    data[INDEX] = (f"# Retry policy index\n\nRevision LANTERN_{state.upper()}\n{rule}\n").encode()
    return data


def classify(text):
    for state in ORDERS["first"]:
        if state not in ("delete", "new-chat"):
            value = sources(state)[INDEX].decode()
            if text in (value, value.removesuffix("\n")):
                return state
    if INDEX in text.replace("\\", "/") and any(x in text for x in (
            "Unable to resolve nonexistent file", "does not exist or is not accessible")):
        return "missing"
    raise ValueError("unverified read")


def request(prefix):
    return "read_file", {"filePath": prefix + INDEX.replace("/", "\\"), "startLine": 1, "endLine": 40}
