# Held-out Python intervals at large offsets and widths

[Six additional solutions](2026-12-18-interval-output-and-mutation.md)
were tested on the same twenty cases and a new four-cell grid. The
earlier table below retains its own cohort.

**Qwen4 35B Q4 and Qwen3 4B Instruct 2507 Q6 each passed all 20
checks.** Both returned the exact sorted intervals and preserved
both inputs on five geometries under all four coordinate settings.
Their original frozen results remain **105/105** and **98/105**,
respectively. Both replies were fenced.

Across 18 distinct implementations from 21 deployments, every
original result, input-mutation verdict and exception type matched
between the small geometry and its three coordinate transforms.
Changing coordinate size left the existing correctness differences
in place. [Per-source results, inputs and exact receipts](2026-12-14-interval-coordinate-scale-wasi.json)
? [Original interval comparison](2026-12-13-archived-interval-subtraction.md)

| Archived deployment | Frozen | Small | Positive offset | Negative offset | Trillion-unit scale | Small exact result | Small unchanged input |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4 35B Q4, four GPU expert layers, high | 105/105 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Qwen3 4B Instruct 2507 Q6, GPU | 98/105 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Qwen3.5 4B Q6 CPU, full 12 | 72/105 | 2/5 | 2/5 | 2/5 | 2/5 | 2/5 | 5/5 |
| Qwen3.5 4B Q6 CPU, common coding | 72/105 | 2/5 | 2/5 | 2/5 | 2/5 | 2/5 | 5/5 |
| Qwen3.5 4B Q6 GPU33, full 12 | 67/105 | 1/5 | 1/5 | 1/5 | 1/5 | 1/5 | 5/5 |
| Qwen3.5 4B Q6 GPU33, qualification | 67/105 | 1/5 | 1/5 | 1/5 | 1/5 | 1/5 | 5/5 |
| Qwen3 8B Q4 GPU37 | 57/105 | 2/5 | 2/5 | 2/5 | 2/5 | 2/5 | 5/5 |
| Qwen3.5 2B Q6 GPU25 | 44/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Qwen3.5 0.8B Q8 CPU | 42/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Dhir 2B Q8, common CPU | 39/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Phi-4-mini Q6 CPU | 38/105 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 3/5 |
| Dhir 5B Q4, common CPU | 26/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Dhir 2B Q4, full 12 no repack | 26/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Qwen3 1.7B Q6 GPU, off | 26/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Qwen2.5-Coder 7B Q4 GPU5 | 24/105 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 1/5 |
| Gemma 3 4B QAT Q4_0 GPU35 | 22/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Dhir 2B Q4, common CPU | 11/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Dhir 2B Q4, full 12 stock repack | 11/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Qwen2.5-Coder 14B Q4 CPU | 11/105 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 2/5 |
| LFM2.5 1.2B Q6 CPU | 8/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |
| Dhir 2B Q4, common GPU | 5/105 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 5/5 |

The five geometries cover an interior hole, touching cuts that join
into one hole, nested and invalid intervals, duplicate and disjoint
base intervals, and single-unit spans. The test shifts endpoints by
2^60 + 7 in either direction and separately multiplies both input and
expected coordinates by 10^12. The reference enumerates a small
integer domain once. The derived expected large-coordinate results
come from exact integer transforms of that reference.

The authored interval sweep passed 20/20. A float-roundtrip control
passed 5/5 with small integers and 5/5 at the selected large widths.
It failed all ten shifted cases, where nearby coordinates collapsed
to the same floating-point value. An authored implementation that
sorted the input lists in place returned the right intervals in
all 20 checks and passed only 8/20 jointly. The separate checks
therefore retain output correctness even when input mutation fails.

The verified source produced 360 candidate calls inside bounded
WASI CPython 3.12 guests. The comparison keeps exact result equality,
input preservation and failure type separate. It uses five fixed
geometries and supplies no asymptotic runtime measurement or new
model generation. All 21 corresponding native configurations retain
their old frozen grades. [Canonical matrix adoption](2026-12-14-interval-coordinate-scale-matrix-adoption.json)
