# Bonsai finishes the four-file merge at medium effort with 32 thinking tokens

Medium effort with a **32-token reasoning cap** returned complete raw Python
in **907.27 seconds** and passed **all six isolated behavior groups**. The
earlier 256-token medium arm used the identical 499-token rendered prompt and
reached the 1,200-second deadline before completing. The 32-token run began
showing code **367.86 seconds earlier**. With thinking off, Bonsai passed the
same checks in **789.98 seconds**.

| Run | First visible code | Result |
|---|---:|---|
| Thinking off | 368.91 s | Complete at 789.98 s and 6/6 behavior groups |
| Medium, cap 32 | 426.67 s | Complete at 907.27 s and 6/6 behavior groups |
| Medium, cap 256 | 794.53 s | Deadline at 1,200 s with incomplete code |
| Xhigh, cap 256 | 925.78 s | Deadline at 1,200 s with incomplete code |

The two medium runs use the same CPU runtime, PTQ1_0 weights, four input
files, 4K slot, 3.5 GiB resident ceiling, one MTP proposal, greedy sampler
and 2,048-token total reply allowance. Between those runs the only changed
request field and native flag are the reasoning cap. The shorter run began
reasoning at 359.44 s and exhausted its cap. It completed generation at
279 tokens, with raw Python that preserved the signature, kept unknown
keys and isolated nested mutable objects. The monitored Windows records
matched after clean owned Job closure. Available RAM and available commit
reached separate sampled minima of 3.25 and 9.09 GiB.

Use thinking off for this measured merge profile. Keep medium/32 as a
qualified alternative when a future held-out task benefits from reasoning.
This experiment changed the cap for medium. A cap-matched xhigh run and
an actual changed-rule save remain open.

[Exact native answer and WASI grade](2026-12-17-bonsai-four-file-medium-cap32-native.json) ·
[Original effort pair and thinking-off comparison](2026-12-17-bonsai-four-file-xhigh.md) ·
[Canonical adoption](2026-12-17-bonsai-four-file-medium-cap32-adoption.json)
