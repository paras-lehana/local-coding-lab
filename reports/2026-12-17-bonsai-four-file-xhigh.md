# Bonsai xhigh on the matched four-file Python task

Bonsai 2.5 27B PTQ1_0 `xhigh` reached the 1,200-second request deadline with an incomplete answer. It started streaming reasoning after 389.88 seconds and produced its first visible code after 925.78 seconds. The native log confirms activation of the 256-token thinking budget and its exhaustion. The surviving stream contains 1,119 reasoning characters and 537 visible characters. The owned CPU Job closed. The complete-output syntax and behavior grades remain unset. [Exact request and closure evidence](2026-12-17-bonsai-four-file-xhigh-native.json)

| Setting | Input tokens | First code | Full case outcome |
|---|---:|---:|---|
| [Thinking off](2026-12-17-bonsai-four-attachment-implementation.md) | 501 | 368.91 s | Raw Python completed in 789.98 s and passed 6/6 |
| `xhigh`, 256-token thinking cap | 537 | 925.78 s | Incomplete at 1,200 s |
| [`medium`, 256-token thinking cap](2026-12-17-bonsai-four-file-medium-native.json) | 499 | 794.53 s | Incomplete at 1,200 s |

Both measured arms used the same four source messages, CPU-only 4K F16 K/V, 3.5 GiB working-set ceiling, a single MTP proposal, greedy seed 73 and the 2,048-token total output allowance. The `xhigh` arm enabled native reasoning, added the cap and rendered the `xhigh` template. It entered with 7.90 GiB available RAM and 11.03 GiB available commit. The lowest samples were 3.61 and 9.83 GiB. The terminal cause was the request deadline.

Both live `/apply-template` responses contain all four unaltered source bodies. `Medium` used its full 256-token reasoning budget and started visible code **131.25 seconds earlier** than `xhigh`. At the shared boundary of **386 generated tokens**, `medium` reached the boundary in 1,020.36 seconds and `xhigh` reached it in 1,197.72 seconds. The input counts and generated tokens differed. `Medium` produced 1,032 visible characters before the deadline, versus 537 for `xhigh`. Both code streams are incomplete and ungraded. [Matched per-token timings](2026-12-17-bonsai-four-file-effort-telemetry.json)

The result supports thinking off for this exact task under the existing deadline. The separate Continue file-recovery test uses three frozen workspaces and a 4K local endpoint. Its first action is the unchanged-rule control. [Prepared workbench profiles](2026-12-17-bonsai-lantern-editor-preflight.json)
