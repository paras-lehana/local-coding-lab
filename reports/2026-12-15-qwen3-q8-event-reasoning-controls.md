# Qwen3 0.6B Q8_0 reasoning controls for event reconciliation

**Sampler retest.** The independent Windows CPU harness linked and
passed all **12 upstream cases**, the UTF-8 boundary checks and both
additional budget cases. The 384-token arm entered the forced closing
sequence at indices 385 and 386 of the authored token stream. The
unrestricted arm reached its 1,024-token horizon without a forced close.
The four compiler stages, linker and sampler each closed their Job.
Peak Job commit was 93.91 MiB during compilation and 2.57 MiB for
the sampler itself. The test used authored tokens and zero model
generation calls. The weighted comparison still needs its native
replies. [Exact execution receipt](2026-12-15-qwen3-q8-model-free-sampler.json)
· [Harness](../experiments/cpu-memory/qwen_reasoning_budget_smoke.cpp)

The pinned Qwen3 template rendered thinking-on, `high`, and `xhigh` to the same **337 token IDs**. Thinking-off reproduced the earlier **341-token** input. With this Qwen3 template, use thinking-on and a specified reasoning budget as the comparison. The earlier thinking-off answer scored **1/12**. Quality with thinking enabled still needs actual replies. [Exact native render and token receipts](2026-12-15-qwen3-q8-event-reasoning-controls.json) · [Earlier Q8 result](2026-12-15-qwen3-q8-event-result.md)

| Template setting | Native input tokens | Capacity left after 1,024 output tokens and a 128-token margin |
|---|---:|---:|
| Thinking off | 341 | 555 |
| Thinking on | 337 | 559 |
| Thinking on, high | 337 | 559 |
| Thinking on, xhigh | 337 | 559 |

Four bounded renderer Jobs and two vocabulary-only tokenizer Jobs closed successfully. The three thinking-on variants use the same rendered bytes and therefore share one tokenizer observation. The changed template removes the empty thinking block appended by the off setting. The authored collector control verified the actual outbound payloads for **384** and **unrestricted** reasoning, separate capture of reasoning text, and rejection of a response stopped by the output limit. Both weighted requests retain the same 1,024 total output allowance, 90-second deadline, seed, sampling settings, and frozen user message from the tier's earlier run.

| Live reservation | Outcome | Physical RAM evidence |
|---|---|---|
| Q8 thinking pair during Bolt's idle period | Reviewed, zero model requests, original observer resumed | 4.53 GiB observed at peak. The review measured 4.18 GiB against a 4.25 GiB native entry floor. |
| Bolt canvas encoder | Window closed with zero processes | 1,346 samples, peak 4.57 GiB against 4.60 GiB required. |
| Matched Qwen3 Q4 | Window closed with zero model requests | 1,348 samples, peak 3.74 GiB against 4.75 GiB required. |

The standalone Q8 reasoning observer confirmed all three closures and begins with a small Windows memory poller. It waits for three samples at **4.45 GiB available RAM** before creating the reviewed worker, which rechecks the same **4.25 GiB** native minimum. The larger initial margin covers the observed review dip. The original sampler build stopped on an unresolved logging symbol. The retest supplies that support function and preserves the original failure receipt.
