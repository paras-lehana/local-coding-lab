# Qwen3.5 0.8B Q4 inventory bug fix under a smaller RAM profile

All five requests completed in a CPU-only Windows Job capped at
**1.25 GiB**. The best unmodified frozen result was **6/10**, from
sampled seed 74. It also passed **8/18** when inventory balances carried
across calls. All five replies used a Markdown fence despite the
request for raw Python. Seed 75 repeated its visible output exactly.
[Native and isolated grade evidence](2026-12-16-qwen35-q4-bounded-inventory-native.json)

| Request | Frozen, original evaluator | Carried stock | Reset stock | Rejection left stock unchanged | Wall time |
|---|---:|---:|---:|---:|---:|
| Greedy 73 | Screened | Unscored | Unscored | Unscored | 11.47 s |
| Sample 73 | 2/10 | 0/18 | 3/18 | 1/8 | 8.00 s |
| Sample 74 | 6/10 | 8/18 | 11/18 | 5/8 | 14.70 s |
| Sample 75 | Screened | Unscored | Unscored | Unscored | 9.35 s |
| Repeat 75 | Screened | Unscored | Unscored | Unscored | 9.61 s |

Seed 73 adds quantities to stock. Seed 74 validates first and builds an
aggregate, but its aggregate loop checks for negative entries and omits
the cumulative availability check. It can still permit over-reservation
and rejects some valid calls with unused stock entries. The Qwen3 0.6B
Q8 comparison topped out at **3/18** carried checks, even though all
five of its extracted functions entered the original evaluator. Qwen4
Q4 and Qwen2.5-Coder 14B Q4 retain their prior **18/18** on this holdout.
[Previous compact run](2026-12-16-qwen3-q8-inventory-seeds-native.md)
· [Earlier 18/18 results](2026-12-14-inventory-transaction-holdout-wasi.md)

The three screened replies were syntactically valid and used
`type(qty).__name__` in error display. A separate guest rerun allowed
only that expression and only on the two verified source hashes.
Greedy passed **4/10 frozen and 1/18 carried**. Seed 75 passed **1/10
and 0/18**, with the identical repeat linked to the same function.
Greedy only changes a newly built dictionary. Seed 75 increments
stock when it should decrement it. These diagnostic values leave
the original grader dispositions untouched.
[Exact screening diagnosis and guest receipts](2026-12-16-qwen35-q4-inventory-exact-screen-diagnostic.json)

The pinned b13016 CPU runtime used four threads, one 2K slot, q8_0
K/V in RAM, no repack, no drafting, and thinking off. The five visible
streams confirmed their sampler and cap, reported 167 prompt tokens
and zero cached prompt tokens. Generation ran at **30.39–32.21 tok/s**.
The process peaked at **0.638 GiB resident** and **0.366 GiB private**.
The Windows Job peaked at **0.366 GiB**. The new trial required
**4.25 GiB free physical RAM and 4.75 GiB free commit** at launch,
with live stops at 3 GiB for each. The old Qwen3.5 event-test floors
remain assigned to that separate queue.

The first prelaunch attempt stopped at a checker specific to b11838.
The fresh b13016 scope verified the CPU runtime and exact no-offload
arguments, retained all 25 reviewed stopping records, and closed
with identical event inventories. The weighted observer resumed.
The five native calls add four settings to the ledger. The screened
diagnostic adds zero native calls.
[Coverage table](2026-12-16-experiment-tables-qwen35-q4-bounded-inventory-v1/index.md) · [Ledger adoption](2026-12-16-qwen35-q4-bounded-inventory-adoption.json)
