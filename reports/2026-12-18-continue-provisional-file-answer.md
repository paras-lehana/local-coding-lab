# Continue can show a stale file value beside the correction

**Both the screen and the next request kept the provisional value
when the endpoint sent it.** When the endpoint withheld that text
and sent the same read call, Continue showed only the final answer.
This happened in two matched pairs, one with a changed file and one
with a missing file.

These are four real Windows VS Code sessions using Continue 2.0.0
with recorded responses. No model ran. The four client observations
add zero model attempts or scores. No production editor settings
changed.

## Measured results

| File on disk | First assistant message | Old text before read | Old text in next request | Visible after final |
|---|---|---|---|---|
| Changed | Old value and read | Yes | Yes | Both old and new values |
| Changed | Read only | No | No | New value only |
| Missing | Old value and read | Yes | Yes | Old value and a null answer |
| Missing | Read only | No | No | Null answer only |

The initial user message mentioned neither marker. Each session
opened a clean isolated profile on the same VS Code binary. The
only operation issued by the fixture was a read of `logs/आज.txt`.
The file had either changed to `marker=peach-562` with a trailing
newline or was absent. English and Hindi decoy files remained
available in all four cases. Their hashes and the initial fixture
were checked again on exit. No decoy value came back.

Four samples per session checked the rendered text and the position
of the matching characters in the visible viewport. The checks ran
before the read call, at the tool transition, after the tool result
reached the endpoint and after the final. The original question
already contained the literal `null`. Only a second visible instance
after the final counted as the missing-file reply. Neither the
provisional nor the correct value was inferred from a timing delay.

## Why the error result matters

On both changed-file reads the tool call ID and returned bytes
matched the native case exactly. On the missing-file reads the
call ID matched, but Continue said the file “does not exist or is
not accessible.” The frozen native test had a definitive
`FILE_NOT_FOUND` result. The editor's message also permits an
access problem. Here the fixture independently established absence.

**A failed read alone cannot authorize creating or replacing an
instruction file.** Treat that source as unverified until a permitted
check establishes its state. The null response here was recorded
in advance, so it cannot establish how a model would handle the
ambiguous client message.

## Method and limits

1. Select the plain-history, originally required Q8 changed and
   missing pairs from the [48-case native comparison](2026-12-17-qwen35-0p8b-prior-answer-format.md).
   Match the two response digests and second request digest for
   each archived case. Use the real current question without the
   constructed previous exchange in the client. This isolates the
   display of the recorded reply.
2. Use an isolated Continue Agent session and a loopback endpoint.
   Translate the function argument from `path` to Continue's
   `filepath`. Keep the call ID and target. Deliver the non-streaming
   record as streaming deltas. In the forward case send the old
   answer before the call. In the second case omit that content.
   Keep the source files and final answer fixed within each pair.
3. Capture both the editor's view and what it sends next. Check
   the role sequence and literal read result before releasing the
   recorded answer. Close the isolated window and loopback server
   after each session. All four closed. Two initial UI selection
   probes ended before submission because a narrow toolbar hid
   the selected mode label. Checking the selected menu option
   resolved this. Earlier single-file pilot runs are excluded.
4. The record models one possible ordering of text and tool events.
   The original non-streaming response cannot establish the order a
   native stream would use. The endpoints used fresh local aliases.
   The recorded answer was fixed. This experiment cannot estimate a
   gain in reasoning, speed or general accuracy. It does not test
   Copilot, a deployment change, or real code editing.

## Implication for instruction-heavy coding

For a turn explicitly limited to fetching a current policy, keep
unverified assistant text out of the transcript sent to the editor.
Validate the requested action, the call ID, exact path and source
bytes. Then obtain a fresh final or show the read error. For general
chat a tool call may follow visible text, so any buffering policy
must also test its effect on first visible output and cancellation.
Do not discard arbitrary assistant text globally.

Next compare that behavior with live inference using the exact
Continue history and its error wording. Verify a saved edit against
a changed policy and a denied read independently. The Qwen4 coding
reference stays unchanged.

[Sanitized observations](2026-12-18-continue-provisional-file-answer.json) ·
[Verification code](../scripts/verify_continue_recorded_reads.py) ·
[Original response hashes](2026-12-17-qwen35-0p8b-prior-answer-format-native.json)

Run `python -m scripts.verify_continue_recorded_reads` to check the
published observations against the native evidence. The verifier
does not launch an editor or run a model.
