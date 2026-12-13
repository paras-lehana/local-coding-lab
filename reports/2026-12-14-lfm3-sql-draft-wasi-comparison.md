# LFM3 SQLite drafts under natural output and a query envelope

Across three matched LFM3 deployments, the natural streams contained
**39 closed SQL fences** and never delivered a final answer. The
strongest draft passed **8/20**. Every other draft instance scored
**0/20**. The three grammar-constrained runs reached a normal finish
and each query scored **0/20**.
[Exact stream, query and test receipts](2026-12-14-lfm3-sql-draft-wasi-comparison.json)

| Deployment | Closed drafts | Distinct drafts | First closed draft | Best natural draft | Grammar-constrained result |
|---|---:|---:|---:|---|---|
| Base Q4_K_M | 20 | 18 | 45.44 s | 0/20 | 0/20 in 177.02 s |
| Base Q6_K | 4 | 4 | 212.59 s | 0/20 | 0/20 in 281.69 s |
| QAD-Q4_0 | 15 | 12 | 8.31 s | 8/20 at draft 12, 168.56 s | 0/20 in 32.17 s |

The best QAD draft used one minimum start and maximum end per resource.
It passed when each resource had a single merged interval. It filled gaps
between disjoint bookings in the other twelve fixtures. For example, the
expected ranges ending at 76 and starting again at 77 became a single
range. The last three drafts each returned to **0/20**. Stopping at the
first fence would have selected **0/20** for each deployment.

The exact text of each closed SELECT or WITH draft was checked against
the original 20 synthetic booking fixtures in mount-free WASI SQLite
3.42.0. Exact duplicate query bytes shared a measurement. The two
authored controls scored **20/20** and **0/20**. A fresh guest recovered
the one remaining draft after a host stop, bringing the total to
**37 distinct queries**, including the three grammar-constrained replies.
All original deadlines, output cutoffs and final-answer grades are
preserved. No model was loaded for this replay.
[Matched native cohort](2026-12-12-lfm3-sql-cohort-canonical-adoption.json) · [New diagnostic columns](2026-12-14-lfm3-sql-draft-matrix-adoption.json)
