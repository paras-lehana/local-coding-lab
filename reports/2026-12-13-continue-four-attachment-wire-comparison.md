# Six Continue runs with the same four attached files

I rechecked the original requests, streamed responses and recorder receipts.
All six actually delivered the same four source files and core question.
The latest user text had two whitespace variants in the Continue attachment
labels. Prior messages, installed models, runtime settings and output
allowances varied. The timings describe each recorded deployment.
[Per-request hashes, original receipts and manual review](2026-12-13-continue-four-attachment-wire-comparison.json)

| Deployment | Output limit | First visible text | Recorded response | Outcome | Correct items visible out of six |
|---|---:|---:|---:|---|---:|
| Qwen4‑35B‑A3B Q4 | 1,024 | 128.42 s | 193.31 s | Complete | 6 |
| Dory 4B Q5 | 384 | 88.34 s | 191.42 s | Output limit | 3 |
| Gemma 3 12B QAT | 512 | 210.48 s | 389.59 s | Interrupted transport | 3 |
| Olmo 3 7B IQ4_XS | 192 | 89.06 s | 141.34 s | Output limit | 2 |
| Param‑1 2.9B Q4 | 192 | 26.33 s | 51.73 s | Output limit | 0 |
| Qwen2.5‑Coder‑14B Q4 | 512 | 171.47 s | 393.28 s | Interrupted transport | 3 |

The six review items cover Python rule precedence, explicit falsy
overrides, override-only keys, nested data ownership, value and mutation
tests, and the list of files received. Partial replies retain the
observations above and have no completed quality score. In the text
received, Gemma and Coder 14B both reversed the falsy-override rule.
Dory identified that rule correctly before reaching its output limit.
Param‑1 quoted the contract while misidentifying its source as the
active Python rule.

## Separate save attempts

- **Qwen4 later saved an edit.** The accepted proposal and saved file
  have the same Python syntax tree. The file differs from the proposal
  by one final line feed. The same saved bytes reached the confined
  grader and passed **6/6 groups for 12/12 points**. This save used the
  original rule. The changed-rule editor answer remains open.
  [Owned save and follow-up boundary](2026-12-11-qwen4-continue-cpu8k-saved-edit-and-followup-stop.json)
  · [Exact isolated saved-file grade](2026-12-11-qwen4-continue-exact-saved-merge-behavior.json)
- **Dory started a separate edit attempt.** The request offered ten
  tools. The recorder closed after 12 response bytes, before visible
  text or a tool call. All ten synthetic workspace files still match
  the pre-edit baseline. [Dory editor receipt](2026-12-07-dory-4b-q5-normal-continue.json)

For the next comparison, hold the actual system message, prior turns, source
files, output allowance and deadline constant. Give each admitted model
enough slot capacity for the measured input plus the common output reserve.
Keep the read-only diagnosis, accepted save and same-chat changed-rule
reread as separately verifiable results. Measure first visible text and
completion independently.
