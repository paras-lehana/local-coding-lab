# Verified two-turn long history at up to 52,231 input tokens

The audit checked 26 archived runs from the 15–16 October Windows campaign.
It verified 175 completed SSE requests, one empty interrupted stream and 162
successful tool replies. Twenty-five runs answered both user turns and
returned all six typed facts. Twenty gave the correct ledger count, 19
also followed the complete output and read-inventory contract, and 17 did
that within 1,200 seconds. This is a regrade of historical inference.
[Machine-readable receipt](2026-12-13-archived-long-history-verification.json)
[Filterable configuration matrix](2026-12-13-experiment-tables-history-wire-v1/index.md)
[Archive-to-matrix receipt](2026-12-13-history-wire-matrix-adoption.json)

Each run starts from AGENTS.md, follows its linked rules, reads a synthetic
120-, 320- or 640-record ledger and returns its count. The follow-up changes
the runtime revision and retry limit, disables ledger rereads and asks
for markers from the beginning, middle and end, the updated settings,
and the absent port. The exact ledger remained in the follow-up API
request in every completed run. The checker reconstructed the full
serialized message list, reassembled the streamed answers and tool
calls, checked tool-return bytes against each version of the frozen file,
and verified reported token and timing receipts against the stream.
Within each record count, the frozen case hash is the same. Runtime,
sampling, model tokenization and hardware placement vary across deploys.

## Results by deployment

The token columns show the largest completed input and the cache hits on
the first follow-up request. A hit is a server-reported token count.
Wall time includes both turns, source discovery, reads and generation.
The contract requires the correct READY count, six typed values, exact
JSON keys, a fresh runtime read and the correct read inventory.

| Records | Deployment | Peak input | First follow-up cached | Follow-up prefill | Reported count | Facts | Whole contract | Wall |
|---:|---|---:|---:|---:|---:|---:|---|---:|
| 120 | Qwen3-Coder 30B UD-Q4, balanced | 9,974 | 9,808 | 0.92 s | 120 | 6/6 | Fail | 96.62 s |
| 120 | Qwen3.6 Q4, batch 512 | 11,138 | 10,765 | 0.66 s | 120 | 6/6 | Pass | 112.00 s |
| 120 | Qwen3.6 Q4, expert cache 1,536 MiB | 10,765 | 10,364 | 0.84 s | 120 | 6/6 | Pass | 123.55 s |
| 120 | Qwen3.6 Q4, no expert cache repeat | 11,067 | 10,549 | 1.03 s | 120 | 6/6 | Pass | 133.97 s |
| 120 | Qwen3.6 Q4, public scenario control | 11,067 | 10,549 | 0.92 s | 120 | 6/6 | Pass | 134.17 s |
| 120 | Qwen3.6 Q4, expert cache 3,072 MiB | 10,891 | 10,500 | 0.89 s | 120 | 6/6 | Pass | 135.39 s |
| 120 | GLM-4.7-Flash UD-Q4, f16 KV | 9,634 | 9,415 | 1.11 s | 243 | 6/6 | Fail | 153.84 s |
| 120 | Qwen3.6 Q5, balanced | 10,909 | 10,395 | 1.11 s | 120 | 6/6 | Pass | 171.81 s |
| 120 | Qwen3.6 Q4, matched mmap | 10,959 | 10,480 | 1.41 s | 120 | 6/6 | Pass | 175.86 s |
| 120 | GLM-4.7-Flash Q5, balanced | 10,168 | 9,831 | 1.29 s | 243 | 6/6 | Fail | 213.25 s |
| 120 | Kimi Linear 48B Q4, f16 KV | 17,277 | 17,101 | 1.28 s | 242 | 6/6 | Fail | 236.12 s |
| 120 | Qwen3.6 Q4, CPU q8_0 KV | 11,621 | 11,235 | 1.22 s | 120 | 6/6 | Pass | 241.74 s |
| 120 | Gemma 4 26B A4B QAT Q4_0, balanced | 10,664 | 10,215 | 1.40 s | 120 | 6/6 | Pass | 247.11 s |
| 120 | GLM-4.7-Flash UD-Q4, balanced | 11,396 | 11,177 | 1.10 s | 120 | 6/6 | Pass | 259.86 s |
| 120 | GLM-4.7-Flash UD-Q6, balanced | 10,137 | 9,736 | 1.58 s | 242 | 6/6 | Fail | 261.08 s |
| 120 | Qwen3-Coder-Next Q4, initial | 657 | — | — | — | — | Interrupted | 383.36 s |
| 120 | Qwen3.6 Q6, matched mmap | 11,396 | 11,065 | 5.16 s | 120 | 6/6 | Pass | 628.74 s |
| 120 | Qwen3-Coder-Next Q4, recovery | 10,102 | 9,937 | 27.14 s | 120 | 6/6 | Pass | 1,177.59 s |
| 120 | Gemma 4 31B dense QAT Q4_0, CPU KV | 10,133 | 0 | 513.07 s | 120 | 6/6 | Pass · extended | 2,029.03 s |
| 320 | Qwen3.6 Q4, extended control | 26,097 | 25,677 | 0.95 s | 320 | 6/6 | Pass | 243.83 s |
| 320 | Gemma 4 26B A4B QAT Q4_0, 64K | 26,172 | 25,603 | 1.45 s | 318 | 6/6 | Fail | 467.05 s |
| 640 | Qwen3.6 Q4, expert cache 2,048 MiB | 52,030 | 51,565 | 0.74 s | 640 | 6/6 | Pass | 365.38 s |
| 640 | Qwen3.6 Q4, historical GPU30 | 52,029 | 51,616 | 1.00 s | 640 | 6/6 | Pass | 448.06 s |
| 640 | Gemma 4 26B A4B QAT Q4_0, 64K | 52,231 | 51,086 | 1.41 s | 640 | 6/6 | Pass | 631.56 s |
| 640 | Qwen3.6 Q4, matched mmap | 51,580 | 51,246 | 1.47 s | 640 | 6/6 | Pass | 724.06 s |
| 640 | Qwen3.6 Q6, matched mmap | 51,411 | 51,105 | 4.30 s | 640 | 6/6 | Pass · extended | 3,296.89 s |

## What matters for this PC

- **Fastest verified whole contract at 640 records.** Qwen3.6 Q4 with a
  2,048 MiB expert cache finished in **365.38 s**. Its first follow-up
  reused **51,565 of 51,660 tokens**. Processing the first large ledger
  took **313.23 s** of prefill. The follow-up needed **0.74 s** of prefill
  and first showed its final answer **17.41 s** after the preceding phase
  ended. The whole native profile peaked at **20.38 GiB process RSS** and
  used **5.27 GiB dedicated VRAM at readiness**. These readings include
  model and runtime memory. The archive has no per-rung KV RSS split.
- **Highest verified occupied input on this fixture.** Gemma 4 26B
  QAT reached **52,231** actual input tokens and passed in **631.56 s**.
  Its separate 320-record run returned all six facts and claimed 318.
  Across the profile, process working set peaked at **12.19 GiB** and
  Windows retained at least **13.15 GiB** available RAM.
- **Higher weight precision did not improve this task.** Both Qwen3.6
  mmap quants returned the correct 640 count and 6/6 facts with the
  same runtime, expert placement, B512/uB128, q8_0 KV and sampling.
  Q6 took **3,296.89 s** versus Q4's **724.06 s**. The first large prefill
  took **3,155.55 s** versus **627.19 s** on their first receipt carrying
  the ledger. This one pair cannot isolate the cost of quant math from
  weight residency, disk I/O or differences in generated context.
- **Dense and large MoE controls.** Gemma 4 31B dense at 64K capacity
  answered the 120-record case correctly in **2,029.03 s**. Its first
  follow-up carried the complete prior ledger and reused **zero** tokens,
  spending **513.07 s** on prefill. It reused **10,056** tokens on the
  next tool turn. Coder-Next 80B's initial launch stopped with an empty
  stream on the first request carrying the ledger. Its second profile
  returned the correct count and 6/6 facts in **1,177.59 s** and recovered
  from a misspelled Claude path. The archive has no 640-record completion
  for either of these checkpoints.
- **What full marks hide.** Three GLM runs and Kimi returned 242 or 243
  instead of 120 while answering all six follow-up facts. Qwen3-Coder
  30B answered the facts in **96.62 s** and omitted READY and its read
  inventory. None of the completed runs retried the unavailable ledger.
  Recovery from that particular error and recall with the ledger
  omitted remain separate tests. The 120-record file had 242 physical
  lines. All three failed GLM count requests contained one exact ledger
  return, and their recorded explanations referred to a record numbered
  242. The Kimi request carried two copies and had no recorded explanation
  for its count. [Four transport controls for each of six profiles](2026-12-13-ledger-record-count-line-number-ablation.json)

The 640-record cases are a two-turn controlled retrieval test. The next
live comparison should retain the same source bytes, carryover message
list and phase-level scoring in both fresh and warm runs. Benchmark
count, changed-file truth, retained facts, cache reuse, peak resident
RAM, first visible answer and time to a correct edit individually.
This keeps storage, native context, KV allocation, and IDE behavior
measurable on the same workflow.
[Existing occupied-context controls](2026-12-13-archived-context-ladder-cross-profile.md)
[Current Qwen4 checkpoint replay](2026-12-13-qwen4-12267-checkpoint-live-queue.json)

## The same frozen task in Strata

Four October 18 arms add 24 verified requests. Their case hashes match
the corresponding 120- and 640-record rows above.

| Records | Deployment | Peak input | First follow-up cached | Whole contract | Time |
|---:|---|---:|---:|---|---:|
| 120 | Flash-Next IQ3_XXS, Strata 32K, int8 KV | 10,556 | 10,177 | Pass | 219.01 s |
| 120 | Qwen3.6 Q4, Strata 32K, graphs off | 11,431 | 10,986 | Pass | 250.63 s |
| 120 | Qwen3.6 Q4, llama.cpp 32K, CPU q8_0 KV | 11,383 | 10,975 | Pass | 285.89 s |
| 640 | Flash-Next IQ3_XXS, Strata 128K, int8 KV | 51,534 | 50,853 | Empty final | 468.08 s to last SSE event |

Both Qwen3.6 deployments used the same named GGUF and passed. The
Strata run took **35.27 s less**. Expert placement, KV policy, batches
and generated context differ. This is a profile comparison. Flash-Next
32K and Qwen3.6 on llama.cpp delivered byte-identical final answers.
Flash-Next's 128K setup returned READY 640 and reread the changed file.
The final request still held the exact ledger and reused **51,481 of
51,534 tokens**. Its terminal reason was stop with no visible final.
The two earlier final-turn diagnostic replays returned all six facts.
The original two-turn run remains incomplete.
[Flash final stream and retry evidence](2026-12-13-flash-long-history-close-retry-controls.json)

## Reproduce the archive audit

The report stores case, trial, answer, individual request and independent
stream hashes without publishing the workstation archive. Use the
original matching captures from the three named October campaign folders.

```powershell
python -B scripts/verify_archived_long_history.py local-data archived-history.json
```
