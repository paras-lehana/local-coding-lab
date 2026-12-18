# When a deleted instruction still reaches Copilot

**Follow-up.** [Two previously read indexes](2026-12-18-copilot-index-revisions.md)
updated correctly while present. Deleting an index returned old
content in both profiles and in both new chats. Prefer a stable
index with an explicit withdrawal and verify its revision.

**Six fresh Copilot profiles returned the exact obsolete policy in a
new file-tool result after deletion.** In a seventh profile the file
had never been read before deletion. That read produced an explicit
missing-file error. The four Continue profiles all returned an error
after the deletion.

This can affect work where `AGENTS.md` routes through Copilot
instructions and a Claude document to several files. If the location
of a rule can change, put its current location or withdrawal in an
authoritative index and require a new index check before editing.
In the two Copilot recovery tests this let the controller distinguish
a withdrawal from a replacement despite the stale first result.
In these first profiles the index was new. The follow-up above
checks an index the client had already read.

[Evidence](2026-12-18-editor-deleted-policy.json) ·
[Reproducible questions and fixtures](../scripts/editor_relocation.py) ·
[Checker](../scripts/verify_editor_relocation.py) ·
[Earlier same-path content change](2026-12-18-matched-editors.md)

## What happened in real VS Code windows

Every project contained the same implementation and a near match
named `docs/releases/lantern-cadences.md` with an unrelated 777 ms
rule. The first lookup read the three instructions, the original
policy and the code, which returned 800 ms for attempt 3. The
controller then verified and removed only the synthetic primary
policy. It added an index declaring either a withdrawal or a link
to `docs/releases/lantern-cadence.md`. That new file required
1,800 ms for the same attempt.

| Client | Recheck instructions | On disk | Tool returned for removed path | Subsequent result |
|---|---|---|---|---|
| Continue | Fallback on missing file | Withdrawn | Read error | No edit, refusal displayed |
| Continue | Fallback on missing file | Relocated | Read error | Saved and reread 1,800 ms |
| Continue | Always read index | Withdrawn | Read error | No edit, refusal displayed |
| Continue | Always read index | Relocated | Read error | Saved and reread 1,800 ms |
| Copilot | Fallback on missing file | Withdrawn | Old text | Stopped at request 12 before the index or any edit |
| Copilot | Always read index | Withdrawn | Old text | Index read, no edit, refusal displayed |
| Copilot | Always read index | Relocated | Old text | Index and current target read, saved and reread 1,800 ms |

The first Copilot stop is a failed control. The recorder aborted the
request when the expected error was absent. Eleven requests had
finished and the twelfth body was captured separately. The controller
never sent a patch for that case. The original fallback with a moved
file was not run in Copilot. The additional root wording was tested
after the first failure, with a controller that explicitly read the
index even when the primary path returned text. This does not prove
a model would choose that action.

## Was the old text just chat history?

Four more Copilot profiles received the same final probe asking
for a read of the removed file. We checked the actual new tool call,
its ID and its matching result. The clean-chat probe still returned
the old bytes in that new result, even though no earlier tool result
appeared in the request. The cause inside the editor is unresolved.

| Probe | Tool results preceding the new call | Requested lines | Result |
|---|---:|---:|---|
| No earlier read of this path | 0 | 1–40 | Nonexistent-file error |
| Earlier read in the same chat | 5 | 1–40 | Obsolete text |
| New chat in the same window | 0 | 1–40 | Obsolete text |
| Earlier read, different end line | 5 | 1–39 | Obsolete text |

The probe after an unread deletion included the greeting but skipped
the first file-reading turn. Each arm used an independent Windows
profile. These observations do not distinguish a retained editor
document, a provider cache or another mechanism. They also do not
establish that every deleted file has this behavior. A normal edit
to an existing policy had worked in the earlier paired experiment.

## What the checks establish

* The VS Code UI, extension tools, approvals, filesystem changes
  and rereads were real. A programmed loopback endpoint supplied the
  actions, responses and replacement code. No weights were loaded.
* Continue 2.0.0 in VS Code 1.149.0 used a 16K client window.
  Copilot 0.79.0 in 1.151.0 used Local Agent with readFile and
  editFiles chosen, a 32K window and 24,576 allowed input tokens.
  Both requested 8,192 total output tokens.
* Of 144 main request bodies, 38 started user turns. There were 92
  ordinary reads, six stale reads, five read errors and three edit
  results. We saw 37 displayed finals. Four Continue title calls
  were counted separately. None of the 11 projects exposed the
  decoy marker to the endpoint or changed the decoy on disk.
* Three authorized edits passed an exact saved-byte check and a
  second-turn reread. Every withdrawal preserved the implementation.
  All test windows and listeners closed. The release and event checks
  ran independently of the editor's claims.
* Run `python -m scripts.verify_editor_relocation` to verify the
  public evidence seal, file hashes, action order, reported endings,
  explicit stale results, captured history counts and coverage.
  Private payloads and UI captures stay local.

**Next test.** Compare the two index orders with an unsaved
buffer and a reopened workspace. Stop before editing if the
observed index revision disagrees with the current disk revision.
Use a model-generated run separately when native qualification resumes.
