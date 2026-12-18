# What Copilot and Continue read before you save

[Follow-up after Undo](2026-12-18-undo-recovery.md) · The latest read was correct in both arms. A new conversation removed the discarded revision.

[Remote SSH follow-up](2026-12-18-remote-editor-drafts.md) · The two Copilot profiles on each host matched the local draft, selection and Undo results.

**Both clients could read a draft that was absent from disk.** In the
Copilot default test, sending the chat also saved a second, unrelated
file. Turning off ordinary file auto-save did not prevent that save.
For an instruction-heavy task, decide which version should govern,
save the intended files and verify the revision before running tests.

[Evidence](2026-12-18-editor-drafts.json) · [Verifier](../scripts/verify_editor_drafts.py)
· [Fixture](../scripts/editor_buffer.py) · [Restart comparison](2026-12-18-copilot-workspace-restart.md)

## What changed on disk

I edited two existing, named files in separate tabs of one isolated
workspace. The active one withdrew the policy. The other contained an
unrelated scratch note. Each tab showed an unsaved change for at least
4.9 seconds, including a check immediately before submitting the same
read-only question. There was no previous tool history.

| VS Code 1.151.0 with Copilot 0.79.0 | Default | `chat.saveBeforeSend` set to `false` |
|---|---|---|
| `files.autoSave` | off | off |
| Dirty tabs just before submission | 2 | 2 |
| First request observed after the last check | 969 ms | 938 ms |
| Instruction on disk at first request | Withdrawal | Original |
| Scratch note on disk at first request | Changed | Original |
| Instruction returned by the tool | Withdrawal | Withdrawal |
| Unsaved tabs after the answer | 0 | 2 |

Both initial requests lacked the revision text. Neither request pair
contained the name or marker from the scratch note. A disk write and
transmission to the model are separate events. The observed intervals
bound the check-to-request time. They do not time the save itself.
The installed workbench defaults the chat setting to true and calls
`saveAll` with `includeUntitled` false. The comparison covers two named
files and one profile per setting. Untitled files were outside this test.

## What an explicit read returned

Four more fresh windows used the same five questions and index states.
Each tool request targeted `docs/rules/index.md`. Copilot requested
lines 1–40 and Continue requested the file. The complete results agreed
apart from one trailing newline, which Copilot omitted. Each row below
covers four tool responses, two per client.

| Step | Disk on return | Visible editor | Tool read |
|---|---|---|---|
| Open original | Original | Original | Original |
| Withdraw rule in a draft | Original | Withdrawal | Withdrawal |
| Manually save | Withdrawal | Withdrawal | Withdrawal |
| Restore the rule in a draft | Withdrawal | Restored link | Restored link |
| Undo the restoration | Withdrawal | Withdrawal | Withdrawal |

That gives **8/8 draft reads** with the editor text and **12/12 clean
reads** matching disk. The two extra paired-file reads above bring the
total to 22. Both five-step Copilot runs used `chat.saveBeforeSend`
set to `false`. Continue 2.0.0 ran in the lab's separate portable
VS Code 1.149.0 profile. The clients had 32K and 16K contexts respectively
and an 8,192-token answer allowance. These are observations of the
specified builds and request paths. They do not isolate a version effect.

## Did selection expose the revision before the tool ran?

| Current user message | Copilot | Continue |
|---|---|---|
| Two unselected drafts | 0/2 | 0/2 |
| Two deliberately selected drafts | 2/2 | 0/2 |
| After Undo, ordinary sequence | 1/1 | 0/1 |
| After Undo, selection explicitly cleared | 0/1 | 0/1 |

The first Copilot sequence revealed an active selection in the submitted
message after Undo. In a separate pair of windows I deliberately selected
the entire draft twice and cleared the selection after Undo. Copilot
sent both selected revisions as attachments in their respective user
messages. Its last question still carried both in **earlier** user
messages and the preceding tool results. Continue delivered the drafts
through the explicit tool. Both clients kept the earlier tool history.
The ordinary and selected histories explain how a prompt can contain two
incompatible revisions even when the final tool read is correct.

## How to use this in a coding session

1. Review any unrelated unsaved work before sending Copilot chat. If
   you prefer manual saves, test `"chat.saveBeforeSend": false` in the
   intended profile. This setting alone does not isolate a draft.
2. Save only the policy and code revisions that should govern the run.
   Clear accidental selections. Ask the agent to cite the active index
   revision and check the saved file independently before editing.
3. Record the current user attachment, historical text, latest read and
   saved contents separately. For a withdrawn rule, verify that the
   index explicitly records the withdrawal. [Deleted paths can return
   stale instructions](2026-12-18-editor-deleted-policy.md).

## Reproduction and scope

Use fresh disposable profiles and the [five stages](../scripts/editor_buffer.py).
Turn off file auto-save. Serve a scripted OpenAI-compatible loopback
endpoint. On each incoming question request one `read_file` call, then
return a distinct marker after receiving the tool output. Ask the exact
[revision question](../scripts/editor_index.py). Capture the file tree,
visible text, dirty flag, both request bodies and the displayed marker.
Repeat with selections on the two dirty steps and a collapsed selection
after Undo. In independent fresh profiles, repeat just the withdrawal
with the scratch note and each chat-save setting. Inspect disk before
submission, at both requests and after the answer. Save any remaining
synthetic drafts for controlled cleanup.

Six completed processes produced 44 checked chat payloads. Three earlier
attempts were excluded. The default save triggered an unexpected disk
change in the first. In the next two, Undo restored only part of the
text. The final driver checked for the exact clean revision after each
bounded series of undo actions. All nine processes and their listeners
closed. No owner settings or files changed.

The public evidence contains hashes and derived results. Run
`python -m scripts.verify_editor_drafts` from the repository to check
that record. The private messages and profiles stay off GitHub. This
experiment measured the actual client file tools using scripted
responses. It did not test generated code, SSH behavior, model quality
or inference speed. No ranking or deployment changed.
