# Inkling Compact32 four-file implementation at a 32-token reasoning cap

Compact32 returned raw Python and passed all six original behavior groups. The retry reused the first 32-token attempt's exact rendered prompt, request body and native arguments. Both trials used the same four source bodies and a single 3,072-token CPU slot with F16 K/V, a 1.5 GiB working-set cap, greedy sampling, and 2,048 maximum output tokens. The frozen whole-request deadline was 1,200 seconds.

| Attempt | Reasoning cap | First visible text | Terminal result | Behavior |
|---|---:|---:|---|---:|
| [Compact32 baseline](2026-12-17-inkling32-four-attachment-implementation-native.json) | 128 | 142.31 s | Complete at 315.09 s | 6/6 |
| [Compact32 first 32-token attempt](2026-12-17-inkling32-four-attachment-cap32-native.json) | 32 | 101.23 s | Available RAM crossed the 3 GiB floor | Ungraded |
| [Compact32 exact retry](2026-12-17-inkling32-four-attachment-cap32-retry-native.json) | 32 | 100.67 s | Complete at 311.70 s | 6/6 |

The retry reproduced all 1,406 visible characters from the interrupted reply before sending the last 18 characters. Its first visible text arrived 41.64 seconds before the completed 128-token run, while the entire request finished 3.39 seconds sooner. Native logs show 574 input tokens, 458 completion tokens, 6.96 tok/s prefill and 1.99 tok/s generation. The lowest sampled availability was 5.95 GiB physical RAM and 9.59 GiB commit. The owned Job closed, and both Windows event snapshots had the same hash.

The unchanged generated file passed the six WASI-isolated groups, including deep mutable isolation, scalar conflicts, false and empty values, invalid roots, nested defaults and repeat calls. The authored control passed 6/6 and the original buggy implementation passed 0/6. Both completed Inkling arms recovered behavior under supplied context. The failed-read, self-discovered file and saved changed-rule tests still determine editor readiness.
