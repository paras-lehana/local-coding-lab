# Bonsai xhigh on the matched four-file Python task

Bonsai 2.5 27B PTQ1_0 `xhigh` reached the 1,200-second request deadline with an incomplete answer. It started streaming reasoning after 389.88 seconds and produced its first visible code after 925.78 seconds. The native log confirms activation of the 256-token thinking budget and its exhaustion. The surviving stream contains 1,119 reasoning characters and 537 visible characters. The owned CPU Job closed. The complete-output syntax and behavior grades remain unset. [Exact request and closure evidence](2026-12-17-bonsai-four-file-xhigh-native.json)

| Setting | Input tokens | First code | Full case outcome |
|---|---:|---:|---|
| [Thinking off](2026-12-17-bonsai-four-attachment-implementation.md) | 501 | 368.91 s | Raw Python completed in 789.98 s and passed 6/6 |
| `xhigh`, 256-token thinking cap | 537 | 925.78 s | Incomplete at 1,200 s |
| `medium`, 256-token thinking cap | Pending | Pending | Admitted separately on the same task and budgets |

Both measured arms used the same four source messages, CPU-only 4K F16 K/V, 3.5 GiB working-set ceiling, a single MTP proposal, greedy seed 73 and the 2,048-token total output allowance. The `xhigh` arm enabled native reasoning, added the cap and rendered the `xhigh` template. It entered with 7.90 GiB available RAM and 11.03 GiB available commit. The lowest samples were 3.61 and 9.83 GiB. The terminal cause was the request deadline.

The live `/apply-template` responses for `xhigh` and `medium` differ and both contain all four unaltered source bodies. The `medium` comparison retains the same cap. The result supports thinking off for this model and this exact task under the existing deadline. More complex file recovery and live saved changes still need their own comparison. [Template and budget provenance](2026-12-17-bonsai-four-file-xhigh-native.json)
