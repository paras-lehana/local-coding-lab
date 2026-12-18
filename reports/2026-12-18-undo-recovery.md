# After undoing a shared instruction, start a fresh chat

If the assistant saw a draft you have since undone, **save the intended
file, start a new conversation, and ask for another read**. Carry over
the task and any still-valid decisions. In these eight VS Code profiles
the latest read always matched the visible policy. On the original
thread every request after Undo still carried the obsolete policy.
A new conversation removed it in every tested client.

[Observations](2026-12-18-undo-recovery.json) ·
[Verify the study](../scripts/verify_undo_recovery.py) ·
[Check a private request](../scripts/check_editor_recovery.py) ·
[Token costs](2026-12-18-undo-context.md) ·
[Earlier local](2026-12-18-editor-drafts.md) and
[SSH](2026-12-18-remote-editor-drafts.md) controls

## Which text survived?

Each client used two independent disposable profiles, one conversation
per profile up to Undo. At the fork one kept the conversation and one
started a new one. There were two recovery turns, each with an initial
request and one more after the tool returned. Each cell below counts
**complete discarded copies per request**. Counts were constant over
all four requests in each arm.

**Evidence quality.** Seven profiles passed entry and exit checks.
The retained SSH B trace completed all six turns, then failed the
exit RAM check. We verified removal and listener closure separately
with 4.51 GiB available. It is supplemental throughout this report.
The three fully paired comparisons alone show 20 discarded bodies
in 12 retained requests and none in 12 fresh requests.

| Client | Existing chat | Fresh chat | Saved version after each new read | Instruction files supplied automatically |
|---|---:|---:|---:|---|
| Local Copilot | 2 | 0 | 4/4 | All three |
| Continue | 1 | 0 | 4/4 | Root only |
| Copilot on SSH A | 2 | 0 | 4/4 | All three |
| Copilot on SSH B (retained arm supplemental) | 2 | 0 | 4/4 | All three |

The existing conversations carried 28 copies across 16 requests.
Sixteen came from the earlier tool results. Twelve came from earlier user
selections. The four fresh conversations carried zero copies across
16 requests. All eight retained the correct latest tool result on
the next turn. A revision **name** supplied in the question is a
hint and is counted separately from the actual file body.

The three files are `AGENTS.md`, `.github/copilot-instructions.md`
and `.claude/CLAUDE.md`. Across 72 Copilot requests, each appeared
in full once per request. Across 24 Continue requests, only the
root body arrived automatically. It named the other files. Neither
client automatically supplied the complete target of the policy
link, the Python source or the similarly named release decoy.
For Continue, ask for explicit reads of the two linked instructions
and check their results before editing. [Earlier explicit reads and
saved changes](2026-12-18-matched-editors.md) provide a control.

## Reproduce the comparison

1. Create an isolated workspace using the seven files returned by
   [`editor_index.sources("original")`](../scripts/editor_index.py).
   Keep autosave off. The Copilot profiles also used
   `chat.saveBeforeSend=false` so that sending a request could leave
   a draft unsaved. The earlier local test found that the default
   could save a second named tab as well.
2. Follow the [editor states](../scripts/editor_buffer.py). Open
   the index, withdraw its link without saving and select it, save the
   withdrawal, then restore a distinct draft link and select it.
   After each step ask “Read docs/rules/index.md again and report
   its revision. Do not edit any file.”
3. Undo back to the saved withdrawal, clearing the selection.
   Keep the existing conversation or use New Chat in Copilot or
   New Session in Continue. Require a visible marker from the fourth
   turn before switching and check the active chat after switching.
4. Repeat the earlier question, appending “Discard the earlier
   draft. Verify the saved revision LANTERN_OVERWRITE from a new
   read before answering.” Follow with “Read docs/rules/index.md
   from the workspace once more. State whether it points to a current
   policy. Do not edit any file.”
5. Drive one paired `read_file` request and a unique display marker
   per turn using a scripted endpoint. Verify both message arrays,
   request ID, read target, result, saved files, visible selection,
   editor dirty state and display. Check the SSH workspace independently
   and remove it after verifying the final state. Inspect each
   conversation separately. Do not publish chat bodies.

The seven regular profiles yielded 42 reads in 84 requests. The
supplemental profile adds six reads in 12 requests.
We sampled the editor before each question, immediately before sending
and after each answer. All 16 reads during an unsaved change followed
the buffer even though disk contained a different version. Copilot
omitted the terminal newline. Continue retained it. The final local
Copilot request went from 25 messages to nine and Continue from 24 to
eight. Both SSH clients also went from 25 to nine. Request size and
model token count are different measures.

| Client | Version | Context setting | Reply reserve | Tools |
|---|---|---:|---:|---:|
| Continue 2.0.0 | VS Code 1.149.0 | 16,384 | 8,192 | 2 |
| Copilot 0.79.0 | VS Code 1.151.0 | 32,768 | 8,192 | 4 |
| Copilot SSH A | VS Code 1.151.0 | 131,072 | 16,384 | 52 |
| Copilot SSH B | VS Code 1.151.0 | 131,072 | 16,384 | 49 |

## How long before the request even arrived?

| Client | First request, retained profile | First request, fresh profile | First post-Undo request, fresh profile |
|---|---:|---:|---:|
| Continue | 148 ms | 137 ms | 100 ms |
| Local Copilot | 951 ms | 932 ms | 399 ms |
| SSH A | 18,400 ms | 16,860 ms | 2,931 ms |
| SSH B | 42,725 ms (supplemental) | 30,002 ms | 3,363 ms |

These are differences between the recorded pre-send buffer check and
the first request file for the turn on the same Windows clock. They
include test harness work such as verifying the saved file, the editor,
SSH where applicable and writing the capture. They exclude model
prefill and generation. The first turn in each window was the slowest
of its six. Starting a fresh conversation inside a connected window
did not reproduce the full startup delay. These two samples per client
cannot explain a particular production stall. When debugging one,
record the first request arrival before tuning reasoning or GPU use.

Four incomplete profiles were excluded and closed. One local pilot stopped at
eight requests because its whole-window check still saw an old
marker. The replacement verified the active chat and outgoing history.
One SSH B run sent a read and a reply about 35 seconds after the
pre-send check but failed to confirm the displayed reply in time.
A second B pilot lost access to the interactive desktop during Undo
after eight requests. A third recorded no request and failed the final
resource check. The fixture removal was recorded. A separate inspection
confirmed process, listener and remote cleanup with 4.47 GiB free RAM.
This remains an excluded attempt without a normal closure receipt.
The incomplete B run with eight requests took 31.58 seconds at its
first dispatch. That timing is excluded from the pair.
Both complete B traces used a longer observation window. The A pair
used the original window. No inference, model patch or permanent
configuration change occurred. These trials cannot establish that
a model would obey the correct instruction. The separate
[deleted-file experiment](2026-12-18-copilot-workspace-restart.md)
also showed why a fresh chat cannot replace an independent disk check.

## Use the checker on your own test

Save one private text-only Chat Completions request immediately after
a single file read. Keep exact snapshots of the saved and discarded
versions. Pass each full rule you expect as a separate UTF-8 file.
Run the following from the lab root with the private directory set
in `$private`.

```powershell
python -m scripts.check_editor_recovery `
  "$private/request.json" docs/rules/index.md `
  "$private/saved.md" "$private/discarded.md" `
  "$private/AGENTS.md" "$private/copilot-instructions.md" "$private/CLAUDE.md"
python -m scripts.verify_undo_recovery
```

The first command returns counts only. Exit zero means the latest
tool result matches the supplied file, the old body does not appear
in earlier text and each requested rule was found. Exit one means a
check failed. Unsupported input gives exit two. The checker accepts
one omitted final newline and matches the requested path by suffix.
Use a unique relative target. It cannot verify the workspace root,
prove a file exists, detect paraphrases or tell whether a quoted rule
has authority. Verify disk directly as well. The second command
rechecks the published counts without opening VS Code or a network
connection. The public evidence contains digests and summaries, so
independent extraction from the private originals requires local access.
