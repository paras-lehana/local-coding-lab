# Bonsai 2.5 27B stock Q2_0 on the 3080 workstation

The verified upstream-format file served the deterministic greeting in
**9.67 seconds**, with first visible text at **6.75 seconds**. The server
returned exactly `READY` and stopped normally. This was CPU inference with
one 4K slot, thinking and drafting disabled, and a 2.5 GiB resident cap.
[Exact request, timing and closure receipt](2026-12-17-bonsai-stockq2-greeting-native.json)

| Measurement | Result |
|---|---:|
| Publisher weight size | 7,673,194,848 bytes |
| CPU-mapped model buffer | 7,307.12 MiB |
| Peak process working set / private memory | 2.50 / 1.10 GiB |
| Reserved CPU F16 attention KV | 256 MiB |
| Minimum available physical RAM / commit during the trial | 4.70 / 8.84 GiB |
| Available VRAM during CPU inference | 6,253–6,257 MiB |
| Native rendered input / completion | 15 / 2 tokens |

The loaded CPU runtime was the existing verified b13016 variant. Its
log identified the Q2_0 format and 402 Hadamard-folded weights. The
mapped buffer describes the addressable weight file. Working set measures
resident pages, while private memory measures a different part of the
process footprint. The owned Job closed empty with unchanged reviewed
Windows events. This comparison needs more than two decoded tokens to
judge sustained speed.

Prism publishes PTQ1_0, PQ2_0 and stock Q2_0 as packings of the same
ternary checkpoint. Stock Q2_0 requires Hadamard support. The next run
uses the previous four-source coding request, same sampler and same
1,200-second deadline with drafting off. The previously completed PTQ1_0
reference used one draft proposal, so its timing comparison includes
that runtime difference. A matched draft-free pair is still needed to
attribute differences to the packing and execution path.
[Publisher packing documentation](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#packings) ·
[PTQ1_0 four-source grade](2026-12-17-bonsai-four-attachment-implementation.md) ·
[Packing experiment plan](../docs/tasks/2026-12-11-december-article-review/2026-12-17-bonsai-packing-rotation.md)
