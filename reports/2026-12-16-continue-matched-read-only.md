# Matched Continue attachment comparison

All six recorded Continue requests used the same 2,136-byte system message and
delivered the same four synthetic files byte for byte. The earlier chat ranged
from 34 to 630 UTF-8 bytes, counting any prior reasoning that was forwarded.
Four latest user messages match exactly. Gemma 3 and Qwen2.5-Coder used the other
attachment-label whitespace. Each still delivered the exact four file bodies.
[Rebuilt archive](2026-12-13-continue-four-attachment-wire-comparison.md) · [Exact byte counts and hashes](2026-12-16-continue-matched-read-only.json)

| Deployment | Earlier chat bytes | Output limit | Result | Complete grade |
|---|---:|---:|---|---:|
| Qwen4 35B Q4 | 630 | 1,024 | Natural stop | 6/6 |
| Dory 4B Q5 | 383 | 384 | Output limit | Unscored |
| Olmo 3 7B IQ4_XS | 34 | 192 | Output limit | Unscored |
| Param-1 2.9B Q4 | 184 | 192 | Output limit | Unscored |
| Gemma 3 12B QAT | 34 | 512 | Interrupted stream | Unscored |
| Qwen2.5-Coder 14B Q4 | 34 | 512 | Interrupted stream | Unscored |

The separate Qwen4 save passed 6/6 behavior groups on the original rule. The
changed-rule editor save and the Copilot save remain open. Dory's separate edit
attempt produced zero tool calls and left all ten synthetic files unchanged.
[Qwen4 saved-file grade](2026-12-11-qwen4-continue-exact-saved-merge-behavior.json) · [Dory edit capture](2026-12-07-dory-4b-q5-normal-continue.json)

## Reproduce the matched read-only request

Run from the repository root. Use the selected server's exact model alias.
The output is ASCII JSON with escaped non-ASCII source characters.

```powershell
python -B scripts/verify_continue_attachment_request.py lab-model |
  Set-Content -Encoding ascii request.json
python -B scripts/verify_continue_attachment_request.py lab-model `
  --capture path/to/request.body.bin
```

The builder pins the four file hashes and reproduces the exact latest user text
from the Qwen4 capture. This new case uses one short system message, a fresh
chat, one slot, disabled request-level prompt reuse, seed 73, a 1,024-token
response allowance and a 1,200-second request deadline. Verify the model's own
rendered token count and leave another 128 positions beyond the response budget.
Record effective reasoning and cache settings from the engine, first visible
text, total elapsed time and the terminal stream. Use the existing six-item
rubric only on complete answers. The verifier reports any mismatched request
fields and returns a nonzero exit status.

All six originals differ from the new request. The first owned Continue attempt
should capture what the extension actually sends. If it injects a different
system message or options, use the matched packet for direct endpoint replay
and record the normal editor result under its actual settings. For an editor-only
comparison, freeze the first admitted extension request and require the same
system message, history, attachment bytes and effective limits across models.
The read-only result gives no credit for an accepted edit or updated source.

## Native queue

A later native replay held the four sources fixed on LFM3 QAD. Its default
reasoning used the full output allowance without visible text. With a 128-token
reasoning budget it completed a 4/6 answer in 55.74 s.
Compact Qwen3.5 Q6 then finished the same packet in 16.44 s with 2/6.
[Exact model comparison](2026-12-16-qwen35-q6-continue-read-only.md)

At the original evidence snapshot, all 270 admission samples were below the applicable
commit floor. Available RAM peaked at 5.60 GiB and available commit at 6.62 GiB.
The owned observer was still live. Qwen4 and LFM3 both require 12 GiB available
commit. The compact Qwen3.5 path requires at least 6.75 GiB. Keep the existing
serial order and run the fresh attachment trial when its own profile qualifies.
