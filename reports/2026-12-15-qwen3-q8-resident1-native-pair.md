# Qwen3 0.6B Q8 · both reasoning requests at a 1 GiB cap

The **1 GiB working-set profile completed both native requests** and
peaked at **0.781 GiB resident** and **0.228 GiB private memory**. Both
requests hit the 1,024-token output limit. The 384-token thinking arm
emitted partial Python. Unrestricted thinking emitted no final answer.
Neither reply earned a coding score. [Exact native evidence](2026-12-15-qwen3-q8-resident1-native-pair.json)

| Reasoning budget | Total generated tokens | First visible answer | End of stream | Delivery |
|---|---:|---:|---:|---|
| 384 tokens | 1,024 | 29.883 s | 77.105 s | Partial fenced Python |
| Unrestricted | 1,024 | — | 67.997 s | Reasoning only |

The runtime became ready in 4.627 seconds. Available physical RAM was
4.267 GiB at launch and reached a sampled low of 3.223 GiB. The working
set stayed under the 1 GiB cap. The Windows Job closed cleanly and the
hardware-event inventories match. The two requests used the same
337-token rendered input, CPU-only b11838 runtime, 2K slot, q8_0 CPU KV,
seed, output allowance and 90-second per-request limit.
[Original memory-stop comparison](2026-12-15-qwen3-q8-reasoning-384-ram-stop.md)

The case shows the practical trade-off. Capping thought at 384 tokens
left room to begin writing. It still ran out of output before delivering
a usable implementation. I registered a separate extended diagnostic
with **1,536 total output tokens** and **150 seconds per request**. Both
reasoning arms keep the exact prompt and working-set cap. At 337 input
tokens, that leaves 47 tokens beyond the 128-token safety margin in the
same 2,048-token slot. Keep the extended results separate from the
original 90-second comparison.

The extended 384-token arm reached **1,114 generated tokens** on its last
progress line. Windows free RAM fell to **2.451 GiB** and stopped the Job
after **145.032 seconds**. The model's peak working set was still
**0.780 GiB**. The Job closed cleanly and the hardware-event records
match. The unrestricted arm sent no generation request in this diagnostic.
The incomplete stream remains unscored.
