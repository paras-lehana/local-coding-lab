# When a new chat still sees a deleted instruction

**Before reopening**, review the [unsaved draft tests](2026-12-18-editor-drafts.md).
Sending Copilot chat with the default setting saved both named tabs
in a two-file workspace. Either client could read a version that
existed only in the editor.

**Fully closing and reopening the dedicated VS Code process cleared
the stale result in this test.** Reopening the same workspace with
the same profile, endpoint and tools was sufficient. Switching to a
clean profile also returned a missing-file error.

Use this as a recovery option when a read disagrees with disk. For
everyday work, keep an [explicit revision and withdrawal](2026-12-18-copilot-index-revisions.md)
in the index and verify the current file independently before an edit.
Save work first. We did not test a simple window reload, so a full
restart is the only restart procedure this experiment supports.

## What the editor returned

The fixture had two possible states for the same index. The active
one linked a valid policy. The withdrawn one explicitly removed that
authority. A read of the deleted path could therefore report a stale
permission or an obsolete withdrawal.

| Prior state and action | Observed tool result |
|---|---|
| Read the original active file | Correct active revision |
| Delete it and ask in the same chat | Stale active revision |
| New chat with no previous tool messages | Stale active revision |
| Close the test process, reopen with the same profile and start a new chat | Missing file, 42.193 s after the preceding read |
| Restore at the same path with an explicit withdrawal | Correct withdrawal |
| Delete and read again, then start a new chat and read once more | Stale withdrawal both times |
| Close the second process, reopen with a fresh profile and start a new chat | Missing file, 40.632 s after the preceding read |
| Restore the withdrawn revision | Correct withdrawal |

The request before and after the same-profile restart had identical
user messages, model identifier, tool definitions and request settings.
The system messages differed. The controlled responder always issued
the same read of lines 1 through 40 on the exact path. It never
decided what to do from the system message. The observed bytes came
from the real editor tool.

## Waiting in the same window

One additional profile repeated the deletion twice. In each round,
the first read after removal and another in a new chat both returned
obsolete content. We left that process and workspace open, waited
at least 60 seconds without another request, started another chat
and issued the exact same question.

| Deleted version | Time between tool results | Delayed result |
|---|---:|---|
| Original active entry | 71.756 s | Stale active revision |
| Restored withdrawal | 71.710 s | Missing file |

Both gaps were longer than the observed restart intervals. **Waiting
by itself was unreliable.** The second delayed read also shows that a
restart was not required for every recovery. The time of deletion
relative to any background cleanup, the prior edit and test order
could all matter. Two timed reads cannot establish a fixed lifetime
or a causal effect of the policy text.

Across both experiments all five reads while present were current.
Of twelve reads after deletion, nine returned the last body and
three reported an error. Both restart reads and the second delayed
read account for all three errors. The reads within each process
share history and should be interpreted as sequences.

## Scope and checks

Four dedicated Windows VS Code 1.151.0 processes used built-in
Copilot 0.79.0 in Local Agent mode. The only requested tool was
`read_file`. The selected test endpoint advertised a 32,768-token
window, 24,576 input tokens and 8,192 output tokens. Each read
consumed a question and a tool follow-up. We checked all 34 bodies,
17 displayed final markers, call IDs, path, range, disk snapshots
and the closure of all four isolated processes and local listeners.
The three-process sequence used a single absolute workspace path
and two profile directories. The elapsed-time comparison used a
separate synthetic workspace.

No inference, model ranking, owner-window change, Remote SSH test
or unsaved edit is included. This experiment does not identify the
internal cache or establish an expiration time. A fresh error can
also indicate denied access in a real workspace. Independent disk
checks established absence in this fixture.

[Sanitized evidence](2026-12-18-copilot-workspace-restart.json) ·
[Verifier](../scripts/verify_editor_restart.py) ·
[Earlier deleted policy study](2026-12-18-editor-deleted-policy.md)
