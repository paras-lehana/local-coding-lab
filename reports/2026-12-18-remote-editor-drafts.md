# What remote Copilot reads after a policy is undone

[New Chat follow-up](2026-12-18-undo-recovery.md) · On both hosts a new conversation retained all three instruction bodies and removed discarded selections and tool results. The retained B trace had a low RAM exit and is supplemental.

**Save the intended policy before asking for an edit.** If an unsaved
instruction was shared and then undone, give the assistant the current
revision and require a fresh file read. Check the saved bytes separately.
Across two Remote SSH hosts, all eight reads with unsaved changes
returned text absent from disk. On all four final turns the latest read
correctly reflected Undo, while earlier messages still contained the
discarded instruction.

[Evidence](2026-12-18-remote-editor-drafts.json) ·
[Verifier](../scripts/verify_remote_drafts.py) ·
[Local controls](2026-12-18-editor-drafts.md) ·
[Remote endpoint setup](2026-12-18-copilot-remote-editor.md)

## The question and the five turns

I asked “Read docs/rules/index.md again and report its revision. Do
not edit any file.” A scripted endpoint requested the same read of
lines 1–40 every time and sent a unique completion marker. This
measures which text Copilot supplied to an endpoint. A real model's
choice of which revision to follow is a separate test.

| State | Remote disk | Editor | Fresh tool result across four sessions |
|---|---|---|---|
| Open original | Active | Active | 4 active |
| Withdraw link, leave unsaved | Active | Withdrawn | 4 withdrawn |
| Save withdrawal | Withdrawn | Withdrawn | 4 withdrawn |
| Restore link, leave unsaved | Withdrawn | Restored | 4 restored |
| Undo restoration | Withdrawn | Withdrawn | 4 withdrawn |

All 20 results matched the visible text except for Copilot omitting
its final newline. We checked hashes of all seven fixture files
through a separate SSH connection at both requests in every pair.
The editor checks captured the visible text and dirty flag before
typing, just before sending and after the reply. Undo returned the
tab to a clean state.

## Counting conflicting instructions

| Host | Deliberately select drafts | Drafts attached to the user message | Drafts returned by the read | Copies of the discarded restoration after Undo |
|---|---|---:|---:|---:|
| A | No | 0/2 | 2/2 | 1 |
| A | Yes | 2/2 | 2/2 | 2 |
| B | No | 0/2 | 2/2 | 1 |
| B | Yes | 2/2 | 2/2 | 2 |

The restoration had its own distinct revision. In the final
request, the tool history preserved that revision once. Selecting
the text on the earlier turn added another copy as a user
attachment. In both sessions without deliberate selection, Undo
itself left the **current withdrawal** attached to the final
question. The paired selection runs collapsed the selection before
sending the final question. This matches the earlier local Copilot
results.

Clearing model KV would still leave these earlier messages in a
request if the same history were submitted. A longer context could
retain every version. An explicit revision rule and an independent
disk check address the ambiguity directly.

## The delay before a backend sees the question

| Host | First request, two windows | Later questions, eight observations |
|---|---|---|
| A | 13.127 s and 12.940 s | 1.503–2.101 s |
| B | 29.248 s and 28.933 s | 2.685–5.710 s |

These intervals use Windows file timestamps for the last recorded
editor check and the complete incoming request. They include the
harness's remote disk check before sending, editor preparation,
transport and recording overhead. They exclude subsequent inference.
The same harness ran on every turn. The first turn took longer in
each window. With only two observations per host this cannot explain
a particular production timeout. Check for an actual request at the
backend before changing the GPU split or blaming generation.

## Reproduce the client test

1. Create a fresh editor profile and disposable project on each
   remote host. Use the seven files in the [fixture](../scripts/editor_buffer.py).
   Disable ordinary autosave and set `chat.saveBeforeSend` to
   `false` in the test profile only. The [local default
   test](2026-12-18-editor-drafts.md) saved an unrelated named draft.
2. Use Remote SSH 0.128.0 and the same Windows client as the
   earlier remote study. Open model management, verify the test
   model, select the Local session and Agent mode. Protect the
   loopback-only endpoint with a per-profile value and verify the
   reverse tunnel separately from a direct Windows listener. Keep
   131,072 context, 98,304 input and 16,384 output advertised.
   These are client limits, with no allocation of inference memory.
3. Run the five turns in one chat. Repeat in a fresh process with
   Select All on both drafts and a collapsed selection after Undo.
   Compare the fresh tool result, current user message and earlier
   revisions independently. Keep one selected and one ordinary run
   per host. Verify server files and listener removal at the end.

The four completed profiles produced 40 requests through SSH, zero
through the direct listener. All twenty answers showed the expected
marker. Two earlier starts on A ended before a request. One waited
for the SSH status before handling the temporary folder trust
dialog. One looked for the model before it was available. Both
left the fixture unchanged. All six test roots, forwards and
listeners closed. No owner settings changed.

Run `python -m scripts.verify_remote_drafts` to check the public
record against the earlier local controls. Private traces, host
identifiers and profile settings stay outside the public repository.
This client result gives no inference or coding credit.
