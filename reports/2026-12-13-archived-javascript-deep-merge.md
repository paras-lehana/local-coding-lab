# JavaScript deep merge across 37 archived deployments

Qwen4 35B Q4 was the only deployment to pass all eight checks. It wrapped
the implementation in a Markdown fence despite the source-only instruction.
Both Phi-4-mini Q4 replies scored 7/8 and missed the same combined case for
recursive objects, array replacement, and null. The Qwen4 CPU reply took
437.8 seconds. The Phi GPU and CPU replies took 2.2 seconds and 44.9 seconds
respectively, under their original configurations.
[Exact requests, reply hashes and individual check results](2026-12-13-archived-javascript-deep-merge.json)

All 37 original requests contained the same frozen user message and produced
completed replies. Their isolated graders reached all eight checks. There
were 30 distinct implementations after ignoring outer whitespace. The
archive review compared receipts and code text without executing new answers.
Twelve replies were unfenced. An unfenced reply is only a format observation.
[Canonical configuration table](2026-12-13-experiment-tables-js-merge-v1/index.md)

| Frozen check | Deployments passing | Distinct implementations passing |
|---|---:|---:|
| Inputs unchanged immediately after the call | 34/37 | 27/30 |
| Primitive-to-object replacement | 30/37 | 24/30 |
| Object-to-primitive replacement | 26/37 | 20/30 |
| Deep clone of left-only branches | 15/37 | 10/30 |
| Combined object, array, and null behavior | 6/37 | 5/30 |
| Clone and filter objects inside left-side arrays | 6/37 | 5/30 |
| Deep clone of replacement arrays | 5/37 | 5/30 |
| Recursive disallowed-key filtering | 5/37 | 4/30 |

For a merge utility that consumes user-defined configuration, test both the
immediate result and what happens when callers later mutate nested output.
The gap between 34 immediate immutability passes and 15 left-only clone
passes is the main reliability concern in this comparison.

Qwen3.5 9B Q4 at CPU16K went from **4/8 at 152.5 s** with thinking off to
**4/8 at 389.8 s** with a requested 512-token reasoning cap, then **5/8 at
543.0 s** with 1,024. The 512-token reply passed the replacement-array
clone check and lost the left-only clone check. The 1,024-token reply
passed both. Each missed the combined case and the two filtering checks.
The three requests establish a task-specific quality and time trade-off.

Phi-4-mini's Q6 CPU replies each scored **4/8** and the Q8 CPU reply scored
**1/8**. Its two Q4 replies scored **7/8**. These historical runs vary in
settings and timing. Repeat identical requests across quants before treating
this ordering as a general precision effect.
[Frozen benchmark definition](../benchmarks/checks/coding-v1/README.md)

## All 37 original deployments

The table shows three high-impact contract checks alongside the total. The
machine-readable results retain all eight Booleans per deployment. Blank
times mean the archived response did not carry a wire timing value.

| Deployment | Total | Clone left-only | Clone replacement array | Recursive key filtering | Unfenced | Seconds |
|---|---:|---|---|---|---|---:|
| [Qwen4 35B Q4 capped CPU](2026-12-10-three-model-isolated-coding-grades.json) | 8/8 | Pass | Pass | Pass | No | 437.8 |
| [Phi-4-mini Q4 CPU](2026-12-05-phi4-mini-instruct-q4-selected-coding.json) | 7/8 | Pass | Pass | Pass | No | 44.9 |
| [Phi-4-mini Q4 GPU33](2026-12-05-phi4-mini-instruct-gpu-cpu-js-merge.json) | 7/8 | Pass | Pass | Pass | No | 2.2 |
| [Qwen3 4B Thinking 2507 Q6 cap 512](2026-12-04-qwen3-thinking2507-q6-gpu16k-cap512-ttlmerge.json) | 5/8 | Pass | Fail | Fail | No | 10.9 |
| [Qwen3.5 9B Q4 CPU16K cap 1024](2026-12-03-qwen35-9b-q4-cpu16-cap1024-ttlmerge.json) | 5/8 | Pass | Pass | Fail | Yes | 543.0 |
| [Gemma 3 4B QAT Q4_0 GPU35](2026-12-05-gemma3-4b-qat-gpu35-cpukv-js-merge.json) | 4/8 | Fail | Fail | Fail | No | 4.6 |
| [Phi-4-mini Q6 CPU follow-up](2026-12-05-phi4-mini-instruct-q6-matched-three-coding.json) | 4/8 | Pass | Fail | Pass | No | 46.9 |
| [Phi-4-mini Q6 CPU initial](2026-12-04-phi4-mini-instruct-q6-cpu4k-coding-diagnostics.json) | 4/8 | Pass | Fail | Pass | No | 60.4 |
| [Qwen3 8B Q4 GPU37 initial](2026-12-05-qwen3-8b-q4-gpu37-hi-and-jsmerge.json) | 4/8 | Fail | Fail | Fail | No | 3.7 |
| [Qwen3 8B Q4 GPU37 tail-eight](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) | 4/8 | Fail | Fail | Fail | No | 3.6 |
| [Qwen3.5 4B Q6 CPU4K full twelve](2026-12-03-qwen35-4b-q6-cpu4-full12.json) | 4/8 | Pass | Fail | Fail | Yes | 73.7 |
| [Qwen3.5 4B Q6 CPU4K initial](2026-12-03-qwen35-4b-q6-common-coding.json) | 4/8 | Pass | Fail | Fail | Yes | 72.4 |
| [Qwen3.5 4B Q6 GPU2](2026-12-03-qwen35-4b-q6-gpu2-qualification-coding.json) | 4/8 | Pass | Fail | Fail | Yes | 70.9 |
| [Qwen3.5 4B Q6 GPU33 full twelve](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) | 4/8 | Pass | Fail | Fail | Yes | 12.6 |
| [Qwen3.5 4B Q6 GPU33 qualification](2026-12-03-qwen35-4b-q6-gpu33-cpu4-qualification-coding.json) | 4/8 | Pass | Fail | Fail | Yes | 12.2 |
| [Qwen3.5 9B Q4 CPU16K cap 512](2026-12-03-qwen35-9b-q4-cpu16-cap512-ttlmerge.json) | 4/8 | Fail | Pass | Fail | Yes | 389.8 |
| [Qwen3.5 9B Q4 CPU16K off](2026-12-03-qwen35-9b-q4-cpu16-off-ttlmerge.json) | 4/8 | Pass | Fail | Fail | Yes | 152.5 |
| [Qwen3.5 9B Q4 initial](2026-12-03-qwen35-9b-q4-common-coding.json) | 4/8 | Pass | Fail | Fail | Yes | 279.3 |
| [Dhir 2B Q4 CPU](2026-12-02-dhir-q4-common-coding.json) | 3/8 | Fail | Fail | Fail | No | 10.6 |
| [Dhir 2B Q4 GPU](2026-12-03-dhir-q4-gpu-common-coding.json) | 3/8 | Fail | Fail | Fail | No | 0.5 |
| [Dhir 2B Q4 stock repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | 3/8 | Fail | Fail | Fail | No | 10.6 |
| [Dhir 5B Q4 CPU](2026-12-03-dhir5-q4-common-coding.json) | 3/8 | Fail | Fail | Fail | Yes | 9.9 |
| [Gemma 3 4B QAT Q4_0 CPU](2026-12-05-gemma3-4b-qat-cpu4k-js-merge.json) | 3/8 | Fail | Fail | Fail | No | 26.1 |
| [Qwen2.5-Coder 14B Q4 CPU](2026-12-10-three-model-isolated-coding-grades.json) | 3/8 | Fail | Fail | Fail | No | 97.8 |
| [Qwen2.5-Coder 7B Q4 GPU5](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | 3/8 | Fail | Fail | Fail | No | 41.7 |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | 3/8 | Fail | Fail | Fail | No | 3.3 |
| [Qwen3 8B Q4 CPU16K](2026-12-05-qwen3-8b-q4-cpu16k-file-and-selected-coding.json) | 3/8 | Fail | Fail | Fail | No | 54.4 |
| [Qwen3.5 2B Q8 12K](2026-12-04-qwen35-2b-q8-context12-coding-pair.json) | 3/8 | Fail | Fail | Fail | Yes | 4.1 |
| [Qwen3.5 4B Q6 CPU4K cap 512](2026-12-03-qwen35-4b-q6-cpu4-thinking-cap512-ttlmerge.json) | 3/8 | Fail | Fail | Fail | Yes | 182.2 |
| [Dhir 2B Q4 no repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | 2/8 | Fail | Fail | Fail | No | 15.2 |
| [Dhir 2B Q8 CPU](2026-12-02-dhir-q8-common-coding.json) | 2/8 | Fail | Fail | Fail | No | 23.7 |
| [Qwen3 1.7B Q6 GPU16K cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | 2/8 | Pass | Fail | Fail | No | 2.7 |
| [Qwen3.5 2B Q6](2026-12-04-qwen35-2b-q6-full12.json) | 2/8 | Fail | Fail | Fail | No | 5.6 |
| [Phi-4-mini Q8 CPU](2026-12-05-phi4-mini-instruct-q8-selected-coding.json) | 1/8 | Fail | Fail | Fail | No | 66.1 |
| [Qwen3 1.7B Q6 GPU16K off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | 1/8 | Fail | Fail | Fail | No | 2.0 |
| [LFM2.5 1.2B Q6 CPU](2026-12-04-lfm25-12b-q6-hard1g-baseline-actions.json) | 0/8 | Fail | Fail | Fail | No | 19.7 |
| [Qwen3 0.6B Q8 CPU16K](2026-12-04-qwen3-06b-q8-cpu-subset16k-coding-pair.json) | 0/8 | Fail | Fail | Fail | No | 11.0 |
