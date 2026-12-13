# Frozen coding coverage by launch settings

The audit matched **156 captured requests** to the original frozen
prompts across **13 deployment settings**. Within each setting, the
request options, additional messages and 1,200-second deadline match.
The model, runtime, launch identity and token limits remain attached
to the source records. Answers collected under later settings retain
their own results.

Four deployments reached a full frozen verdict on all 12 tasks.
They each returned 12 complete answers and fully passed zero of the
individual tasks. Qwen4 Q4 at default high passed all seven tasks
with full verdicts. Four of its other requests hit the output cap.
One reply reached the source screen before the behavior checks.
This separates delivery reliability from correctness on delivered code.

| Original setting | Complete visible replies | Full frozen verdicts | Fully passing graded tasks | Source |
|---|---:|---:|---:|---|
| Qwen3 1.7B Q6, GPU16K off | 12 | 12 | 0 | [Original](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| Qwen3 1.7B Q6, GPU16K cap 512 | 10 | 9 | 0 | [Original](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |
| Qwen3 1.7B Q6, GPU16K native uncapped | 0 | 0 | 0 | [Original](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-full12-uncapped.json) |
| Qwen3 4B Instruct Q6, GPU16K | 12 | 12 | 0 | [Original](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| Qwen3.5 4B Q6, CPU4K off | 10 | 9 | 0 | [Original](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |
| Qwen3.5 4B Q6, GPU33 4K off | 10 | 10 | 1 | [Original](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| Qwen2.5-Coder 7B Q4, GPU5 16K | 12 | 12 | 0 | [Original](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| Qwen3.5 0.8B Q8, CPU16K | 9 | 8 | 0 | [Original](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| Qwen3.5 2B Q6, GPU25 16K | 11 | 10 | 0 | [Original](2026-12-04-qwen35-2b-q6-full12.json) |
| Dhir 2B Q4, CPU4K stock repack | 12 | 12 | 0 | [Original](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| Dhir 2B Q4, CPU4K no repack | 12 | 11 | 0 | [Original](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| Qwen4 35B Q4, four GPU expert layers, default high | 8 | 7 | 7 | [Original](2026-12-06-qwen4-35b-q4-experts4-intervals3072.json) |
| LFM3 1.7B Q4, CPU8K thinking off | 3 | 2 | 0 | [Original](2026-12-10-lfm3-q4-cpu8k-frozen-full12-and-thinking.json) |

## What remains in the original profiles

A missing final needs another model request. A source screen needs a
review of the existing answer and evaluator boundary. A terminal
answer with no full verdict retains its own review path. Existing
behavior failures require a new implementation to improve the score.

| Original setting | Incomplete delivery | Source screen or load failure | Terminal answer without a full grade |
|---|---|---|---|
| Qwen3 1.7B Q6, GPU16K cap 512 | intervals, two-file invoice | — | worker pool |
| Qwen3 1.7B Q6, GPU16K native uncapped | All 12 | — | — |
| Qwen3.5 4B Q6, CPU4K off | streaming CSV, worker pool | two-file invoice | — |
| Qwen3.5 4B Q6, GPU33 4K off | streaming CSV, worker pool | — | — |
| Qwen3.5 0.8B Q8, CPU16K | streaming CSV, two-file invoice, deep merge | — | worker pool |
| Qwen3.5 2B Q6, GPU25 16K | two-file invoice | TTL/LRU | — |
| Dhir 2B Q4, CPU4K no repack | — | worker pool | — |
| Qwen4 35B Q4, four GPU expert layers, default high | streaming CSV, two-file invoice, worker pool, deep merge | TTL/LRU | — |
| LFM3 1.7B Q4, CPU8K thinking off | intervals, TTL/LRU, dependencies, streaming CSV, scheduling, inventory, reporting SQL, interval SQL, worker pool | — | deep merge |

## Decisions for the next admitted runs

- **Qwen4 default high.** Keep its seven original full passes. Its
  separately capped TTL/LRU and CSV replies, capped invoice reply and
  CPU JavaScript retries have their own results. Four original replies
  need a delivery-focused setting. The original TTL/LRU source screen
  also has a separate diagnostic that allowed the reviewed numbers
  import. [Capped TTL/LRU, CSV and original screen](2026-12-13-archived-ttl-cache.md)
- **Original GPU JavaScript follow-ups.** Both exact 512-token request
  checks pass offline. The early coordinators have no live processes.
  Their prefill predecessor stopped at admission with **6,381 MiB**
  free VRAM against a **7,000 MiB** minimum. Resume under fresh,
  reviewed GPU admission with separately recorded prefill and
  matched coding runs. Preserve the original stopped record.
- **Reasoning and delivery.** Qwen3 1.7B Q6 off returned 12 complete
  replies. At the same 2,048-token total allowance, native uncapped
  thinking produced zero visible finals. The 512-token cap returned
  ten. Retain the worker-pool receipt without a usable verdict.
  [Original capped checks](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json)
- **Dhir repack pair.** All 12 requests were delivered in each setting.
  Stock reached all 12 behavior verdicts. No repack reached 11 after
  the worker-pool implementation failed to load. The comparison
  preserves both replies and their original grades.
  [Worker-pool evidence](2026-12-13-archived-javascript-worker-pools.md)
- **Compact candidates.** The older Qwen3.5 0.8B Q8 worker-pool reply
  has a terminal capture without a behavior verdict. Its three clipped
  answers have matching larger-output comparisons already prepared.
  LFM3's two JavaScript alternatives have separate nine-check
  diagnostics. Its exact TypeScript and invoice replies already have
  frozen grades. The original merge reply remains outside those scores.
  [Compact budget comparison](2026-12-13-compact-coding-input-and-output-cap-calibration.md)
  · [LFM3 isolated reviews](2026-12-10-lfm3-isolated-three-coding-finals.json)

The existing Coder 14B collection records ten complete replies across
twelve cases. It used **6 and 8.5 GiB** working-set ceilings across
its original groups and stays outside the same-setting table.
[Coder 14B collection](2026-12-10-qwen25-coder14-ws8p5-python-b-and-full12-collection.json)

This is coding coverage. The expanded checklist also requires
linked-file and instruction use, occupied context, settings comparisons,
real editor behavior, supported modalities and a model decision.
[Exact request, source and remaining-case pins](2026-12-13-coherent-frozen-coding-coverage.json)
