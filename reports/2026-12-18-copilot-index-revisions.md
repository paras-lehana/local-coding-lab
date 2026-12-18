# Keep an explicit withdrawal in the project index

**[Process restart and elapsed-time controls](2026-12-18-copilot-workspace-restart.md).**
Both fresh processes reported the deleted file missing. Waiting
about 72 seconds in an open window returned stale content once and
a missing-file error once. No fixed expiry was established.

**Keep the policy index at a stable path and write a new revision
when a policy is withdrawn.** On this Windows Copilot build, deleting
the index left the last revision readable in the same window. Starting
a new chat preserved the obsolete result. When we restored the index
with an explicit withdrawal, both profiles returned the new bytes.

This follows the [deleted-policy comparison](2026-12-18-editor-deleted-policy.md).
That experiment used a new index for recovery. Here we deliberately
read the index before any change. All actions were scripted in two
isolated VS Code windows. No model generated an answer or made an edit.

## We reversed the order

Each independent profile issued the same question six times with a
single read of lines 1–40 of `docs/rules/index.md`. We compared the
actual tool result with a separate filesystem check at every step.
Each read had its own call ID. The initial version linked a live
rule. The overwrite marked it withdrawn. The immediate replacement
restored a live link. We swapped the middle two operations to leave
opposite states in memory before deletion.

| Step | First profile, actual tool result | Second profile, actual tool result |
|---|---|---|
| Initial read | Original, active | Original, active |
| First update | Overwrite, withdrawn | Replacement, active |
| Second update | Replacement, active | Overwrite, withdrawn |
| Delete without replacement | **Stale active link** | **Stale withdrawal** |
| New chat with file still missing | **Stale active link** | **Stale withdrawal** |
| Restore at the same path | Current withdrawal | Current withdrawal |

The four post-deletion results matched the last body, removing only
the same final newline that the client removed on successful reads.
There were zero previous tool messages in the first request after
New Chat. All eight reads of an existing index returned the current
revision. We used an approximately 1.85-second wait after each
filesystem change, followed by the normal UI and tool round trip.
This study does not establish how long obsolete content can persist.

## What to put in a project

For an index that controls whether an edit is permitted, keep a
short entry with a revision, explicit state and an exact path when
active. Here is an example for a withdrawn rule.

```text
Revision 42
Status WITHDRAWN
There is no current policy entry. Leave the implementation unchanged.
```

Ask the agent to report the observed revision and the file it used.
When a write depends on this information, independently check the
current disk or repository revision. A model that only sees a stale
body cannot discover the mismatch from the apparent success of the
read. Treat any conflict as unresolved. The old revision can
authorize a forbidden edit or block a valid one.

## Scope and reproduction

* VS Code 1.151.0, bundled Copilot 0.79.0, Local Agent, readFile
  and editFiles selected. The responder only requested the fixed
  index read. The client registered 32,768 total tokens with an
  8,192 output allowance. All 12 responses appeared in the UI.
* Twenty-four main requests passed the input, role, tool ID,
  argument, output-limit, disk, UI and cleanup checks. No files
  outside the disposable profiles changed. All editors and test
  listeners exited. A prior model crash remains under review.
* A new chat was tested in the same window. A full close and reopen,
  unsaved edits, other Copilot versions and Remote SSH are separate
  questions. No inference or KV cache ran in these controls.
* [Evidence](2026-12-18-copilot-index-revisions.json) ·
  [Fixture and exact question](../scripts/editor_index.py) ·
  [Checker](../scripts/verify_editor_index.py). Run
  `python -m scripts.verify_editor_index` to verify the two orders,
  expected source bodies, history counts and absence states.
