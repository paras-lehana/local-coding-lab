# Qwen3.5 0.8B Q4, Q6 and Q8 on the matched inventory fixture

All **15 native requests** finished across the three quants with one
2K CPU slot and the same **1.25 GiB Job cap**. Q4_K_M had the best
observed frozen and carried-stock scores on this fixture. Every quant
failed the raw-source requirement on every reply. Each precision's
exact seed-75 repeat reproduced its own bytes.
[Q8 settings and native grades](2026-12-16-qwen35-q8-bounded-inventory-native.json)
· [Q4 report](2026-12-16-qwen35-q4-bounded-inventory-native.md)
· [Q6 report](2026-12-16-qwen35-q6-bounded-inventory-native.md)

| Weights | Best original frozen | Best original carried | Best carried including exact-source diagnostic | Whole reply | Decode | Peak resident |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 6/10 | 8/18 | 8/18 | 8.00–14.70 s | 30.39–32.21 tok/s | 0.638 GiB |
| Q6_K | 4/10 | 3/18 | 3/18 | 10.82–16.86 s | 24.35–25.76 tok/s | 0.738 GiB |
| Q8_0 | 4/10 | 1/18 | 2/18 | 13.52–18.02 s | 21.08–22.12 tok/s | 0.898 GiB |

The two Q8 responses accepted by the original evaluator failed in
different ways. Greedy changes a temporary aggregate and leaves the
real stock unchanged, giving 4/10 frozen and 1/18 carried. Sample 73
gives 1/10 frozen and 0/18 carried. Three other responses were screened
for type-name formatting. The two distinct screened functions were
graded separately on their original code. Seed 74 reached **2/10 and
2/18** and seed 75 reached **1/10 and 0/18**. Seed 74 subtracts stock
before all requests are verified and rejects valid zero quantities.
The isolated scores leave the original screen outcomes intact.
[Exact-source Q8 diagnostic](2026-12-16-qwen35-q8-inventory-exact-screen-diagnostic.json)

The three arms used the same b13016 CPU binary, same vector of 167
prompt tokens, same sampler, 512-token output cap, q8_0 K/V in RAM,
four threads and reasoning off. They ran serially at varying host load.
Q8 peaked at about **0.366 GiB private commit**. Its minimum sampled
available physical RAM was **3.766 GiB**, with **4.549 GiB** of available
commit. All Jobs recorded normal ownership closure and a matching
Windows event inventory.

Use Q4 as the better compact result for this task. Qwen4 Q4 and
Qwen2.5-Coder 14B Q4 still hold the separate 18/18 carried-stock result.
LFM3 Q4 is the next compact comparator with its own F16 KV recipe and
reviewed residency cap. It compares checkpoints and runtime recipes.
[Trial matrix](2026-12-16-experiment-tables-qwen35-q8-bounded-inventory-v1/index.md) · [Ledger adoption](2026-12-16-qwen35-q8-bounded-inventory-adoption.json)
