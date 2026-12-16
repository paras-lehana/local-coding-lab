# Archived TTL/LRU cache behavior

**Constructor checks.** Across the same 15 perfect frozen deployments,
14 accepted a NaN TTL and nine accepted Boolean capacity. Qwen4 Q4
high/512 alone rejected both. All 15 retained correct fractional expiry.
[Supplemental constructor results](2026-12-16-ttl-constructors-across-archive.md)

**Larger live capacities.** All 15 perfect frozen deployments passed the nine
behavior checks at capacities 32, 128 and 512. Their traced insert work grew
with capacity even on equal-length insert sequences. The new table shows
per-deployment work and the three separately qualified controls.
[Larger-capacity results](2026-12-14-ttl-live-capacity-growth-aot.md)

**Follow-up.** All 15 deployments with a perfect frozen score completed
five supplemental clock and expiry cases. Qwen4 Q4 high/512 failed
the two large-integer cases and the other 14 deployments passed all five.
[Supplemental results](2026-12-14-ttl-clock-boundaries.md)

The original task tests four invalid constructor inputs and thirty
stateful traces. These receipts cover **57 original native requests**.
**51** reached all behavior checks, and **six** stopped at source
screening or loading. **15 deployments passed 34/34**, representing
**13 distinct implementations**. One Flint result applies to two
verified native replies with identical selected Python. This review
executed no model-generated code.

**Qwen3.5 4B Q6 on GPU33** completed the fastest passing archived
reply in **14.64 s**. The response used a Markdown fence. **Dory 4B
Q5** was the only 34/34 reply in the archive delivered without fencing,
finishing in **211.67 s**. Dory and Bonsai each let a separate NaN TTL
case retain the cached value after the clock advanced. **Qwen4 35B
Q4 high with a 512-token reasoning ceiling** passed its frozen checks
and rejected NaN on the unchanged candidate in its separate probe.
[Qwen4 NaN check](2026-12-07-qwen4-35b-q4-ttl-nan-diagnostic.json)
· [Dory NaN check](2026-12-07-dory-4b-ttl-lru-nan-diagnostic.json)
· [Bonsai NaN check](2026-12-07-bonsai-2p5-gpu30-ttl-nan-diagnostic.json)

Twenty deployments rejected all four invalid constructor arguments
and failed every trace. The receipts classify the first failure in each
trace as an unexpected hit, unexpected miss, wrong value, or runtime
error. These signals do not uniquely identify a defect in recency,
expiration or eviction. A fixture that fails on its first mismatch
does not measure errors that would have happened later in the trace.

The matched Qwen3 8B Q4 GPU12K runs scored **34/34** with native
thinking and **5/34** with a 2,048-token reasoning ceiling. Two
Qwen3.5 9B Q4 capped profiles both scored 34/34 at 512 and 1,024
reasoning tokens. Its thinking-off request scored 4/34 and had half
the total output allowance. Keep that difference in the comparison.
[Qwen3 8B native](2026-12-05-qwen3-8b-q4-gpu37-12k-native-on-ttl.json)
· [Qwen3 8B capped](2026-12-05-qwen3-8b-q4-thinking-budget2048-ttl.json)
· [Qwen3.5 9B off](2026-12-03-qwen35-9b-q4-cpu16-off-ttlmerge.json)

## Original frozen behavior

| Deployment alias | Frozen score | Constructor | Traces | Unfenced | Original evidence |
|---|---:|---:|---:|---|---|
| qwen35-4b-q6-gpu33-cpukv4k-lab | 34/34 | 4/4 | 30/30 | No | [8e3fafb8](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| qwen35-4b-q6-gpu33-cpukv4k-lab | 34/34 | 4/4 | 30/30 | No | [7f7ebc2c](2026-12-03-qwen35-4b-q6-gpu33-cpu4-qualification-coding.json) |
| qwen35-9b-lab | 34/34 | 4/4 | 30/30 | No | [bbb44888](2026-12-03-qwen35-9b-q4-common-coding.json) |
| qwen35-9b-lab | 34/34 | 4/4 | 30/30 | No | [6457fc4e](2026-12-03-qwen35-9b-q4-cpu16-cap1024-ttlmerge.json) |
| qwen35-9b-lab | 34/34 | 4/4 | 30/30 | No | [675f93b5](2026-12-03-qwen35-9b-q4-cpu16-cap512-ttlmerge.json) |
| qwen3-8b-q4km-cpu16k-hard2g-off-lab | 34/34 | 4/4 | 30/30 | No | [b837b712](2026-12-05-qwen3-8b-q4-cpu16k-file-and-selected-coding.json) |
| qwen3-8b-q4km-gpu37-gpukv12k-hard7g-on-ttl-lab | 34/34 | 4/4 | 30/30 | No | [f34ea28d](2026-12-05-qwen3-8b-q4-gpu37-12k-native-on-ttl.json) |
| qwen3-8b-q6-ngl28-layerkv12k-hard7g-on-extended-lab | 34/34 | 4/4 | 30/30 | No | [44c9f156](2026-12-05-qwen3-8b-q6-gpu28-native-on-ttl.json) |
| lab-qwen4-35b-ggml-q4km-4k-experts4 | 34/34 | 4/4 | 30/30 | No | [6148a684](2026-12-06-qwen4-35b-q4-experts4-ttl_lru3072-reasoning512-isolated-grade.json) |
| lab-bonsai-2p5-ptq1-4k-gpu30 | 34/34 | 4/4 | 30/30 | No | [a05627ec](2026-12-07-bonsai-2p5-ptq1-gpu30-ttl_lru512.json) |
| lab-dory-4b-q5-k-m-cpu | 34/34 | 4/4 | 30/30 | Yes | [3edf3a74](2026-12-07-dory-4b-q5-cpu-4k-ttl-lru-budget256.json) |
| lab-k2-mova-iq2-cpu4k-files | 34/34 | 4/4 | 30/30 | No | [e9c393d3](2026-12-11-k2-high512-python-isolated-34of34.json) |
| lab-bolt74-official-text-cpu4k | 34/34 | 4/4 | 30/30 | No | [a2824a29](2026-12-12-bolt74-ttl-graded-after-file-ram-stop.json) |
| lab-flint11-intact-iq2-cpu2k | 34/34 (shared) | 4/4 | 30/30 | No | [28cde013](2026-12-12-flint11-matched-coding-isolated-grades.json) |
| lab-flint11-intact-iq2-cpu2k | 34/34 | 4/4 | 30/30 | No | [885fa5ce](2026-12-12-flint11-matched-coding-isolated-grades.json) |
| qwen35-4b-q6-gpu2-4k-lab | 14/34 | 4/4 | 10/30 | No | [3e3bc155](2026-12-03-qwen35-4b-q6-gpu2-qualification-coding.json) |
| qwen35-4b-q6-lab | 13/34 | 4/4 | 9/30 | No | [947baef4](2026-12-03-qwen35-4b-q6-cpu4-thinking-cap512-ttlmerge.json) |
| qwen35-4b-q6-lab | 13/34 | 4/4 | 9/30 | No | [738cee12](2026-12-03-qwen35-4b-q6-cpu4-thinking-uncapped-ttlmerge.json) |
| phi4-mini-instruct-q8-cpu4k-hard2g-lab | 8/34 | 4/4 | 4/30 | No | [8d824141](2026-12-05-phi4-mini-instruct-q4-q6-q8-ttl-precision.json) |
| qwen25-coder7b-q4-partialgpu-cpu16k-lab | 7/34 | 4/4 | 3/30 | No | [574a593a](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| qwen3-4b-instruct2507-q6-gpu16k-q8-lab | 5/34 | 4/4 | 1/30 | No | [04e54c89](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| qwen35-4b-q6-lab | 5/34 | 4/4 | 1/30 | No | [c89d5b8e](2026-12-03-qwen35-4b-q6-common-coding.json) |
| qwen35-4b-q6-lab | 5/34 | 4/4 | 1/30 | No | [666a9d8f](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |
| qwen3-8b-q4km-gpu37-gpukv12k-hard7g-on-ttl-lab | 5/34 | 4/4 | 1/30 | No | [210df033](2026-12-05-qwen3-8b-q4-thinking-budget2048-ttl.json) |
| dhir-lab | 4/34 | 4/4 | 0/30 | No | [c74bdfb0](2026-12-02-dhir-q4-common-coding.json) |
| dhir-lab | 4/34 | 4/4 | 0/30 | No | [b5647361](2026-12-02-dhir-q8-common-coding.json) |
| dhir-lab | 4/34 | 4/4 | 0/30 | No | [7890221c](2026-12-03-dhir-q4-gpu-common-coding.json) |
| dhir-lab | 4/34 | 4/4 | 0/30 | Yes | [50ee7d8e](2026-12-03-dhir5-q4-common-coding.json) |
| qwen35-9b-lab | 4/34 | 4/4 | 0/30 | No | [45b4da4e](2026-12-03-qwen35-9b-q4-cpu16-off-ttlmerge.json) |
| lfm25-12b-q6-hard1g-lab | 4/34 | 4/4 | 0/30 | No | [f06e067b](2026-12-04-lfm25-12b-q6-hard1g-baseline-actions.json) |
| qwen3-4b-thinking2507-q6-gpu16k-q8-lab | 4/34 | 4/4 | 0/30 | No | [aa607238](2026-12-04-qwen3-thinking2507-q6-gpu16k-cap512-ttlmerge.json) |
| gemma3-4b-it-qat-q4_0-cpu4k-hard2g-lab | 4/34 | 4/4 | 0/30 | No | [bf5876b0](2026-12-05-gemma3-4b-qat-cpu4k-ttl.json) |
| gemma3-4b-it-qat-q4_0-gpu35-cpukv4k-hard7g-lab | 4/34 | 4/4 | 0/30 | No | [b1f4042f](2026-12-05-gemma3-4b-qat-gpu35-cpukv-ttl.json) |
| qwen3-8b-q4km-gpu37-gpukv4k-hard7g-off-lab | 4/34 | 4/4 | 0/30 | No | [692312d3](2026-12-05-qwen3-8b-q4-gpu37-fixed12-partial.json) |
| qwen3-8b-q6-ngl28-layerkv4k-hard7g-off-lab | 4/34 | 4/4 | 0/30 | No | [176d7dd4](2026-12-05-qwen3-8b-q6-gpu28-hi-and-ttl.json) |
| lab-gemma3-12b-qat-q4-0-cpu | 4/34 | 4/4 | 0/30 | No | [84077219](2026-12-07-gemma3-12b-qat-cpu-4k-ttl-lru.json) |
| lab-param1-2p9b-instruct-q4-cpu-2k | 4/34 | 4/4 | 0/30 | No | [f2c7cd02](2026-12-07-param1-2p9b-q4-cpu-2k-ttl-lru.json) |
| lab-qwen25-coder-14b-q4-k-m-cpu | 4/34 | 4/4 | 0/30 | No | [f0f2268f](2026-12-07-qwen25-coder-14b-q4-k-m-cpu-4k-ttl-lru.json) |
| lab-qwen25-coder-14b-q4-k-m-cpu | 4/34 | 4/4 | 0/30 | No | [f0615225](2026-12-10-three-model-isolated-coding-grades.json) |
| lab-granite4-h-small-iq2-cpu2k-first | 4/34 | 4/4 | 0/30 | No | [3b21ff7f](2026-12-11-granite-h-small-iq2-cpu4k-frozen-code-reviewed.json) |
| lab-inkling-mini-iq2-cpu2k | 4/34 | 4/4 | 0/30 | Yes | [e0472531](2026-12-11-inkling-mini-iq2-cpu4k-frozen-code-reviewed.json) |
| dhir-lab | 4/34 | 4/4 | 0/30 | No | [5b164d61](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| dhir-lab | 4/34 | 4/4 | 0/30 | No | [08ae0ec8](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| lab-flint11-intact-iq2-cpu2k | 4/34 | 4/4 | 0/30 | No | [48e0c6f0](2026-12-12-flint11-publisher-sampler-isolated-grades.json) |
| qwen3-1.7b-q6-gpu16k-lab | 0/34 | 0/4 | 0/30 | No | [b575a58f](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| qwen3-1.7b-q6-gpu16k-thinking-lab | 0/34 | 0/4 | 0/30 | No | [9350e739](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |
| qwen35-0p8b-q8-cpu0-cpukv16k-lab | 0/34 | 0/4 | 0/30 | No | [fec8a133](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| qwen35-2b-q6-gpu25-cpukv16k-on-lab | 0/34 | 0/4 | 0/30 | No | [bcaefede](2026-12-04-qwen35-2b-q6-nativeon-coding-refusal.json) |
| qwen35-2b-q8-gpu25-cpukv16k-lab | 0/34 | 0/4 | 0/30 | No | [ba39190d](2026-12-04-qwen35-2b-q8-context12-coding-pair.json) |
| lab-olmo3-7b-think-iq4-xs-cpu-2k | 0/34 | 0/4 | 0/30 | No | [c301941b](2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-ttl-preclosed1680-graded.json) |
| lab-qwen3-14b-iq3-xxs-cpu4k | 0/34 | 0/4 | 0/30 | No | [0b55f426](2026-12-10-qwen3-14b-iq3-frozen-prefix-isolated.json) |
| phi4-mini-instruct-q6-cpu4k-hard2g-lab | Screened | — | — | No | [460e9892](2026-12-04-phi4-mini-instruct-q6-cpu4k-coding-diagnostics.json) |
| qwen3-0.6b-q8-cpu-subset16k-lab | Screened | — | — | No | [ddc5b1be](2026-12-04-qwen3-06b-q8-cpu-subset16k-coding-pair.json) |
| qwen35-2b-q6-gpu25-cpukv16k-lab | Screened | — | — | No | [4b84a751](2026-12-04-qwen35-2b-q6-full12.json) |
| phi4-mini-instruct-q4-cpu4k-hard2g-lab | Screened | — | — | No | [39d5d3fa](2026-12-05-phi4-mini-instruct-q4-q6-q8-ttl-precision.json) |
| phi4-mini-instruct-q6-cpu4k-hard2g-lab | Screened | — | — | No | [2536c2a1](2026-12-05-phi4-mini-instruct-q6-matched-three-coding.json) |
| lab-qwen4-35b-ggml-q4km-4k-experts4 | Screened | — | — | No | [d410fa37](2026-12-06-qwen4-35b-q4-experts4-ttl3072-isolated.json) |

## Later WASI replay

Qwen3 0.6B Q8 fails at class definition before any fixture runs. The
Qwen3.5 2B Q6 diagnostic allows its one reviewed lock import and runs
all 34 fixture calls. Every call fails at the constructor because the
model left out the injected clock argument. The original table keeps
both scores unset. The archived Qwen3.5 0.8B Q8 control also revealed
an annotation difference between runtimes. With postponed annotations,
the WASI run matched the original 34 outcomes and error messages.
[Bound replay and controls](2026-12-13-wasi-archived-ttl-screen-diagnostics.json)

## Separate evaluator diagnostics

These runs preserved the original selected code and changed the
grader's allowed operations. They have their own receipts. The
original screen and behavior verdicts remain in the table above.

| Original deployment | Grader change | Diagnostic result | Evidence |
|---|---|---:|---|
| lab-qwen4-35b-ggml-q4km-4k-experts4 | Allow the reviewed numbers import | 34/34 | [d410fa37](2026-12-06-qwen4-35b-q4-experts4-ttl3072-isolated.json) |
| phi4-mini-instruct-q4-cpu4k-hard2g-lab | Allow print with redirected output | 33/34 | [39d5d3fa](2026-12-05-phi4-mini-instruct-q4-ttl-print-diagnostic.json) |
| phi4-mini-instruct-q8-cpu4k-hard2g-lab | Allow print with redirected output | 8/34 | [8d824141](2026-12-05-phi4-mini-instruct-matched-print-ttl-diagnostics.json) |
| phi4-mini-instruct-q6-cpu4k-hard2g-lab | Allow print with redirected output | 4/34 | [460e9892](2026-12-04-phi4-mini-instruct-q6-cpu4k-coding-diagnostics.json) |
| phi4-mini-instruct-q6-cpu4k-hard2g-lab | Allow print with redirected output | 4/34 | [2536c2a1](2026-12-05-phi4-mini-instruct-q4-q6-q8-ttl-precision.json) |

For the next matched cache run, score constructor checks, stateful
expiration/eviction and raw source delivery independently. Keep the
existing NaN probe separate from the 34-check score. Compare output
budgets and reasoning style one at a time.

[Exact request, source and grader receipts](2026-12-13-archived-ttl-cache.json)
· [Original frozen evaluator](../benchmarks/checks/coding-v1/suite.py)
