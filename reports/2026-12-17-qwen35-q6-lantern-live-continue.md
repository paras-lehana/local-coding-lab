# Qwen3.5 Q6 reaches the current policy with a link-resolution cue

The 0.8B Q6_K model read exact files through ordinary Continue Agent.
At 4K, a sentence about Markdown link resolution took it from two
verified files to three, including the current policy. Both runs later
repeated a tool call and stopped without a visible final or a saved edit.

| Profile with thinking off | Verified file bodies | Successful model turns | Terminal errors |
|---|---|---:|---:|
| Original prompt | `.claude/CLAUDE.md`, `src/retry.py` | 9 | 3 |
| Added link-resolution sentence | `.claude/CLAUDE.md`, `docs/rules/current.md`, `src/retry.py` | 12 | 3 |
| Same sentence with an 8K native slot and client budget | `.claude/CLAUDE.md`, `docs/rules/current.md`, `src/retry.py` | 36 | 3 |

The original run copied `../docs/rules/current.md` and `../docs/rules/index.md`
from the Claude router into workspace-relative tool calls, both of which
failed. It then requested the same source file six times. The cue corrected
the current policy path, then the model requested the absent fallback index
nine times despite having read the current policy. Neither run read
`.github/copilot-instructions.md`.

The first nine baseline requests and first twelve cued requests retained
the original user message. Each later HTTP 500 request contained the system
message and assistant/tool history with zero user messages. The native
template explicitly rejected those requests before rendering. The largest
successful rendered input was 2,253 tokens in the baseline and 2,265 in the
cued run, inside the 4,096-token native slot. This separates the observed
client message loss from the model's repeated calls. Both owned Jobs closed
with unchanged monitored Windows records and intact fixture files.

## What the larger context changed

The 8K arm sent the byte-identical initial cued request and doubled verified
native CPU KV reservation from **25.50 to 51.00 MiB**. Peak native resident
RAM moved from about 0.75 to 0.78 GiB. The adapter retained the user message
through request 36 instead of 12. The model made 33 requests for the absent
fallback index and generated no final. The last successful input contained
4,401 native tokens. The next three requests again lacked a user message
and triggered the same template error.

Measured from the first HTTP request, the last 4K success arrived at
43.46 seconds and the last 8K success arrived at 98.10 seconds. The standard
file-trajectory recorder sealed the first 32 8K requests. The remaining
four successful requests were checked separately against their wire hashes
and each repeated the same fallback call with zero visible text. There was
no saved edit. The 8K Job also closed empty with matching Windows events.
[8K trace](2026-12-17-qwen35-q6-lantern-link-cue-8k-live-continue.json) ·
[8K adoption](2026-12-17-qwen35-q6-lantern-link-cue-8k-live-continue-adoption.json)

[Original wire and closure](2026-12-17-qwen35-q6-lantern-baseline-live-continue.json) ·
[Link-cued wire and closure](2026-12-17-qwen35-q6-lantern-link-cue-live-continue.json) ·
[Ledger adoption](2026-12-17-qwen35-q6-lantern-live-continue-adoption.json)
