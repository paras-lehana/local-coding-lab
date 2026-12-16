# Bonsai 2.5 one-proposal CPU coding test reaches the output cap

The frozen TTL/LRU prompt returned **512 output tokens in 1,179.13
seconds**. Bonsai opened a Markdown code fence and ran out of output
inside `put`, before implementing `get`. The prompt asked for raw Python.
The reply has no frozen behavior grade.

| Measurement | Observed |
|---|---:|
| Model and slot | PTQ1_0, 4K CPU F16 |
| Rendered input | 164 tokens |
| First visible text | 138.86 s |
| Decode | 0.491 tok/s |
| Draft tokens accepted | 250/261 (95.8%) |
| CPU K/V buffers | 256 MiB and 6 MiB |
| Peak sampled working set | 2.750 GiB |
| Minimum available host RAM | 2.822 GiB |
| Minimum available commit | 8.044 GiB |

The patched Prism CPU build used one draft proposal, disabled reasoning
and the reviewed 2.75 GiB working-set cap. The 1,200-second request
deadline stayed in force. The stop was the model's output limit.
The owned Job exited and the monitored Windows event history matched
before and after.

The minimum commit had about 45 MiB of headroom above the 8 GiB running
floor. Keep the same prompt, cap and memory profile for the plain and
three-proposal comparisons. Test a larger output allowance separately
with an explicitly longer coding deadline. The earlier 34/34 frozen
grade came from a full reply on a separate GPU30 profile with a
3,072-token output allowance.

[Exact request and stream evidence](2026-12-17-bonsai-one-proposal-frozen-ttl-lru-native.json) · [Matched short-stream controls](2026-12-16-bonsai-four-short-streams.md) · [Earlier GPU30 coding result](2026-12-07-bonsai-2p5-ptq1-gpu30-ttl_lru512.json)
