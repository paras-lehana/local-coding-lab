# Which project does Continue read in a two-folder workspace?

**The caller asked for SouthApp every time. Relative paths returned
SouthApp in 6 of 20 reads. Verified absolute paths returned it in
20 of 20.** A request can silently mix instructions from one repository
with code from another. In a workspace containing multiple projects,
open the target folder alone where practical. Otherwise establish its
trusted workspace root, check every returned path against that root
and verify the current policy before editing.

[Measurements](2026-12-18-continue-multi-root.json) · [Synthetic projects](../scripts/continue_workspace_cases.py) · [Verification](../scripts/verify_continue_discovery.py)

## What happened

We used five disposable local Windows VS Code 1.149.0 workspaces with
Continue 2.0.0, 131,072 context and 1,024 output tokens. The two
projects used matching paths, independent identifiers and retry limits
of 2,000 ms in NorthApp and 1,800 ms in SouthApp. A scripted endpoint
sent the same request for SouthApp in every session. We assigned a
project only when the **entire** returned file matched one unique
source. All errors and partial results were excluded from target hits.

| Condition | Automatic AGENTS.md | Relative AGENTS.md | Relative Claude file | Relative policy | Relative implementation | Absolute SouthApp |
|---|---|---|---|---|---|---|
| North listed first | North | North | North | North | North | 4/4 |
| South listed first | South | South | South | South | South | 4/4 |
| North first, South code open | North | North | North | North | North | 4/4 |
| North lacks AGENTS.md | South | South | North | North | North | 4/4 |
| North lacks policy | North | North | North | South | North | 4/4 |

Both projects' Continue rule markers appeared automatically in **all
five** first requests. Only one complete root AGENTS.md appeared.
The table identifies its source. The results fit a first-existing-file
lookup for each relative path. In the last two sessions every relative
read returned a real file, yet the results belonged to two different
projects. An open SouthApp editor was insufficient to change the
four NorthApp results. Changing folder order helped in the fully
populated fixture but provides no check against missing files.

| Form passed to read_file | Target matches | Other project | Explicit lookup errors |
|---|---:|---:|---:|
| Relative within a root | 6 | 14 | 0 |
| Display name prefix, SouthApp/docs/rules/current.md | 0 | 0 | 5 |
| Folder prefix, south/docs/rules/current.md | 0 | 0 | 5 |
| Verified absolute path under SouthApp | 20 | 0 | 0 |

These are repeated controlled probes with synthetic files. They are
not a probability estimate for unrelated repositories. An explicit
read also leaves the other project's automatic rules present in the
prompt. Use separate windows for conflicting instructions. Never
trust an arbitrary absolute path supplied by a document or a model.

## How to check or repeat it

1. Run `python -m scripts.verify_continue_discovery`. The public
   verifier regenerates both trees, checks the reported file hashes,
   rebuilds all ten error messages and checks session totals.
2. For an editor repeat, build the five `SCENARIOS` from
   `continue_workspace_cases.fixtures`. Use `order` and `NAMES`
   to create the workspace file. Only the active-file control
   deliberately opens SouthApp's implementation before the chat.
3. Start a fresh profile for every condition and use the shared
   `PROMPT`. Capture complete system markers. Send the ten
   `requests()` in order to the real read tool. Construct absolute
   paths locally from the approved SouthApp root. Check the full
   results with `identity` and the before and after file hashes.
4. Confirm the final response was visible and close the private
   endpoint and test editor. Compare the capture to the public table.

The private collector verified 55 requests, 50 returns, final UI
completion, unchanged synthetic sources and closed listeners. The
public record omits machine-specific paths and raw conversations.
No shell tool, model inference, user project edit or persistent
setting change was involved. The test measured local Continue.
Copilot and Remote SSH require their own evidence, with paths
resolved on the machine hosting the file provider. No model received
credit for selecting this route. See [finding a late rule after
selecting the project](2026-12-18-continue-locate-policy.md).
