# How to refresh Continue instructions and keep the chat

**Saving a changed root `AGENTS.md` inside VS Code refreshed both
automatic rules while preserving the conversation.** This is the
simplest option we measured when editing the project instructions.
For changes made by Git or another program, an isolated profile also
refreshed when only its configuration file's modification time changed.

The earlier [window reload experiment](2026-12-18-continue-instruction-refresh.md)
found that a new chat could still use old rules, and that a reload
refreshed them but dropped the prior exchange from the next request.
Here the previous question and answer stayed in every follow-up.

## One change at a time

All seven Windows VS Code 1.149.0 sessions used Continue 2.0.0 Agent,
the same six files, two messages, a scripted local endpoint and fresh
profiles. The final workspace bytes matched across every case. After
the opening exchange we updated the files externally, reserving at
most one file for a real editor save. The test checked the active
source and old line, edited the line, verified the dirty indicator,
pressed Save, then verified both the clean indicator and saved bytes.

| What happened before the second request | Automatic revisions | Prior exchange | Estimated input tokens |
|---|---|---|---:|
| All files updated outside VS Code | Both old | Retained | 887 |
| Same external changes, then opened the correct updated root file | Both old | Retained | 887 |
| Saved `.github/copilot-instructions.md` inside VS Code | Both old | Retained | 887 |
| Saved `AGENTS.md` inside VS Code | Both new | Retained | 885 |
| Saved `.continue/rules/lantern.md` inside VS Code | Both new | Retained | 885 |
| Saved root `CLAUDE.md` inside VS Code | Both new | Retained | 885 |
| All external changes, then advanced only the isolated profile YAML modification time | Both new | Retained | 885 |

**A file can trigger a reload without its own text being supplied.**
Saving root `CLAUDE.md` refreshed the system message, which still
included only root `AGENTS.md` and the Continue rule. The other four
files remained absent. The Copilot filename row concerns how Continue
reacted to saving that file. GitHub Copilot did not handle these calls.

The active extension's save handler invokes `files/changed`. Its local
config check recognizes the root instruction names and the Continue
rules directory. A separate file watcher monitors the active profile's
YAML roughly every second. These mechanisms are consistent with the
results. We did not instrument the handler internally. The tested
extension bundle's SHA-256 was
`bf0cfcb86d297237a4afb6440f98ef0aac062ac7cba25c8cd39f9cd4d95d2be0`.

## Practical workflow for a long coding session

1. Keep a short entry point in root `AGENTS.md`. Name the linked
   instruction paths and ask for a current read of each relevant file.
   Check the actual returned text, including the changed line.
2. Save real edits to the root or Continue rule in the editor. Merely
   opening an externally updated file left the old automatic rules in
   the next request.
3. For an external checkout change, first request an explicit reread.
   To test an automatic refresh without restarting the editor, use the
   active isolated profile's real `config.yaml` and change only its
   last-write timestamp. In our test the controller called Python
   `os.utime` on an existing regular file, kept the access timestamp,
   verified the file contents byte for byte and waited at least ten
   seconds. A watcher can reload the entire profile. Avoid doing this
   while a request or another configuration change is in progress.
   We left normal editor settings and timestamps untouched.
4. Ask for the revision or exact excerpt and verify it. No automatic
   refresh can supply a linked source whose contents the client omits.
   Follow the [bounded read checks](2026-12-18-continue-linked-rules.md)
   if a whole file is long enough to be truncated.

## Evidence and limitations

The [marker recipe](../scripts/verify_continue_routes.py) and prompts
are identical to the [earlier protocol](2026-12-18-continue-instruction-refresh.md#repeat-the-test).
The two markers were unique to their respective paths. No tool ran and the endpoint
returned scripted acknowledgements.
The 14 recorded requests used a 131,072-token window with 1,024
tokens allowed for the answer. The opening prompts matched at 854
estimated Qwen4 tokens. Both follow-up groups matched internally by
message, rendered text and token-vector digests. The unchanged-chat
external control also matched the earlier experiment.

We discarded two partial setup trials before the save. A cursor-key
name was invalid in the first and the second found two files named
`CLAUDE.md`. Each submitted one opening request and closed cleanly.
The successful root-file retry used an absolute workspace path.
All seven scored sessions and both partial ones have separate closure
receipts. Incident history stayed unchanged.

Each cell has one observation. The test demonstrates delivery to the
endpoint. Model compliance with the revised instructions remains open.
Multi-root, Remote SSH, Copilot and other Continue versions still
need their own checks.

[Seven sessions and two exclusions](2026-12-18-continue-saved-rules.json) ·
[Model and runtime decisions](2026-12-18-rtx3080-decision.md)
