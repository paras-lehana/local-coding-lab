# JavaScript worker-pool outcomes across 19 deployments

**14 December follow-up.** The supplemental virtual-time comparison
graded 17 of these exact replies. Two JavaScript loads failed. No graded
reply rejected promptly while a peer was unresolved.
[All supplemental results](2026-12-14-worker-pool-settlement-archive-extension.md)

Eleven archived deployments returned all eleven frozen check verdicts. Two
failed at the evaluator's compile/load step, and six returned no check
verdict. Every original request used the same frozen worker-pool prompt and
received a terminal model reply. The archived grade of each reply was read
through its original request, response and isolation evidence.
[Exact receipts and individual checks](2026-12-13-archived-javascript-worker-pools.json)
· [Canonical configuration table](2026-12-13-experiment-tables-js-pool-v1/index.md)

The top comparable score was **9/11** for Dhir 2B Q4 CPU, including its stock
repack run. Those two replies contained the same implementation after
trimming outer whitespace. Both failed ordered bounded execution and
synchronous success. Both passed the test that checks whether starting new
work stops after the first observed failure.

Qwen2.5-Coder 7B was the only deployment to pass ordered bounded execution.
It scored **5/11** overall and failed the rejection and error-handling
checks required by this contract. Across the eleven complete verdicts,
only three replies passed synchronous success and only two passed stopping
new work after failure. No deployment passed both the ordered bounded
execution check and the early-rejection stop check.

Qwen4's original frozen worker produced no verdict. A separate isolated
liveness probe observed all three callbacks run and the promise still
pending at 200 ms. Gemma 3 4B QAT likewise has no original frozen score.
Its separate **8/11** diagnostic imposed a 300 ms deadline around each
case. That diagnostic found two settlement timeouts and additional worker
starts after failure. Neither diagnostic changes the original frozen grade.
[Qwen4 isolation evidence](2026-12-10-three-model-isolated-coding-grades.json) · [Gemma timeout diagnostic](2026-12-07-gemma3-4b-qat-js-pool-liveness.json)

**13 December follow-up.** Qwen3 1.7B Q6 with a 512-token reasoning
ceiling resolves its returned promise only for empty input. Qwen3.5 9B
Q4 runs a completion check only during empty-input setup. On a valid
nonempty asynchronous input both can leave the caller waiting after
the callbacks finish. The exact sources pass syntax checking. A trusted
pending-promise control reproduced the frozen evaluator's silent exit.
The original behavior verdicts remain unset. Both sources are pinned for
the separate settlement diagnostic, together with the authored control.
[Verified source lines, archived outcomes and authored controls](2026-12-13-worker-pool-silent-exit-source-review.json)

For asynchronous JavaScript, keep the ordered-success, synchronous-success,
and stop-after-failure checks visible independently. A high aggregate
can conceal an unresolved promise in the normal success path.
[Frozen benchmark implementation](../benchmarks/checks/coding-v1/evaluate_js.cjs) · [Receipt reader](../scripts/review_js_pool_checks.py)

## Original deployments

The times are for the original model requests. Check completion and
model-response completion are separate events.

| Deployment | Frozen result | Ordered bounded execution | Synchronous success | Stops starting after failure | Seconds |
|---|---|---|---|---|---:|
| [Dhir 2B Q4 CPU](2026-12-02-dhir-q4-common-coding.json) | 9/11 | Fail | Fail | Pass | 22.3 |
| [Dhir 2B Q4 stock repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | 9/11 | Fail | Fail | Pass | 19.4 |
| [Dhir 2B Q4 GPU](2026-12-03-dhir-q4-gpu-common-coding.json) | 7/11 | Fail | Fail | Fail | 0.9 |
| [Qwen3.5 2B Q6](2026-12-04-qwen35-2b-q6-full12.json) | 7/11 | Fail | Fail | Fail | 6.1 |
| [Dhir 2B Q8 CPU](2026-12-02-dhir-q8-common-coding.json) | 6/11 | Fail | Fail | Fail | 40.7 |
| [LFM2.5 1.2B Q6 CPU](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) | 6/11 | Fail | Fail | Fail | 39.2 |
| [Qwen2.5-Coder 14B Q4 CPU](2026-12-10-three-model-isolated-coding-grades.json) | 6/11 | Fail | Pass | Fail | 135.5 |
| [Qwen2.5-Coder 7B Q4 GPU5](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | 5/11 | Pass | Pass | Fail | 59.8 |
| [Phi-4-mini Q6 CPU](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) | 4/11 | Fail | Fail | Fail | 36.6 |
| [Qwen3 1.7B Q6 GPU16K off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | 4/11 | Fail | Fail | Fail | 1.6 |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | 4/11 | Fail | Pass | Fail | 2.5 |
| [Dhir 2B Q4 no repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | Compile/load failure | ? | ? | ? | 16.2 |
| [Dhir 5B Q4 CPU](2026-12-03-dhir5-q4-common-coding.json) | Compile/load failure | ? | ? | ? | 36.6 |
| [Gemma 3 4B QAT Q4_0 GPU35](2026-12-07-gemma3-4b-qat-js-pool-liveness.json) | No check verdict | ? | ? | ? | 20.1 |
| [Qwen3 1.7B Q6 GPU16K cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | No check verdict | ? | ? | ? | 3.5 |
| [Qwen3 8B Q4 GPU37](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) | No check verdict | ? | ? | ? | 3.0 |
| [Qwen3.5 0.8B Q8 CPU](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) | No check verdict | ? | ? | ? | 31.6 |
| [Qwen3.5 9B Q4 CPU](2026-12-03-qwen35-9b-q4-common-coding.json) | No check verdict | ? | ? | ? | 308.4 |
| [Qwen4 35B Q4 capped CPU](2026-12-10-three-model-isolated-coding-grades.json) | No check verdict | ? | ? | ? | 400.0 |
