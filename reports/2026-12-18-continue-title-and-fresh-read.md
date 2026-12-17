# Continue sent an extra request after “Hi”

**The additional call was for a chat title.** On this Windows
installation of Continue 2.0.0, the first scripted greeting had
already finished streaming when the title request arrived. Disabling
automatic titles in a disposable profile removed that request. The
foreground prompt still consumed 816 Qwen4 tokens in both profiles.
This does not explain a long wait for the first response in Copilot.

## Two matched fresh sessions

Each used the local Continue Agent, a 131,072-token setting, a
1,024-token answer allowance and two available file tools. We typed
`Hi` in a fresh isolated VS Code window. No tool ran in response to
the greeting. A local scripted endpoint returned the same fixed
answer. A separate profile used `disableSessionTitles` in its private
shared settings. It did not touch the user's normal configuration.

| Request | Default | Titles disabled |
|---|---:|---:|
| Greeting | 816 input tokens | 816 |
| Automatic title after first stream | 91 input tokens, 16 allowed output | No call |
| Ask for a fresh root read | 850 input tokens | 850 |
| Follow-up containing the returned root | 907 input tokens | 907 |

The reconstructed foreground prompts matched byte for byte and token
for token. The extra packet had a single user message with the title
instruction and the initial **assistant reply**. It carried no tools
or project revision markers in this test. The measured order concerns
the end of the response stream. We did not measure the time to paint
the answer or evaluate a real model's speed. On a single-slot server
an extra call could compete with another request. That possibility
needs its own timed experiment.

## A stale instruction survived a disk edit

The fresh root `AGENTS.md` contained a marker for the initial revision.
After the greeting, the controller changed the marker on disk, waited
at least 4.5 seconds and sent the follow-up in the same conversation.
Both follow-up system messages still carried the old marker. In both
profiles the explicit `read_file` tool returned all 64 bytes of the
updated file. The final rendered request held **both revisions**.

This gives a practical test for model evaluation. Give the agent
a stable instruction to consult the named policy, put changeable
values in that policy, then require a fresh read with an exact
citation after edits. A changed policy may conflict with earlier
instructions. Resolve which source is authoritative before writing
code. Avoid silently overriding a higher-priority rule.

## Verification

- Observed two cleanly closed sessions and seven loopback requests.
  Checked the extension and editor identity, both messages on screen,
  the controlled disk revision, returned bytes and incident history.
- No live model inference, timing grade or production change. The separate
  earlier incomplete no-tool session was excluded from both comparisons.
  Its unexpected extra request was not preserved in full. The title
  classification is based on the fresh matched control.
- [Normalized evidence](2026-12-18-continue-title-and-fresh-read.json) ·
  [Qwen4 token calibration, limitations and linked files](2026-12-18-continue-linked-rules.md)
- From the repository root, run `python -m scripts.verify_continue_routes`
  to verify the stored comparisons, then
  `python -m unittest discover -s tests -p "test_continue_linked_rules.py"`.
  Private request bodies and editor profiles stay out of the repository.
