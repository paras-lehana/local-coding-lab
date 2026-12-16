# Qwen3.5 0.8B Q6 versus Q4 on the same inventory bug

The Q6_K weight completed all five requests under the verified 1.25 GiB
Windows Job cap. It reached **4/10** on the original frozen checks and
**3/18** on carried stock. Q4_K_M reached **6/10 and 8/18** on the same
fixture at seed 74. The Q6 samples reached no higher carried-stock
grade in the separate diagnostics. Both quants fenced every reply.
[Q6 native results](2026-12-16-qwen35-q6-bounded-inventory-native.json) · [Matched Q4](2026-12-16-qwen35-q4-bounded-inventory-native.md)

| Q6 case | Original frozen | Carried | Reset | Stock unchanged on rejection | Wall time |
|---|---:|---:|---:|---:|---:|
| Greedy 73 | 2/10 | 3/18 | 11/18 | 1/8 | 13.58 s |
| Sample 73 | 4/10 | 1/18 | 4/18 | 8/8 | 16.86 s |
| Sample 74 | Screened | Unscored | Unscored | Unscored | 10.82 s |
| Sample 75 | Screened | Unscored | Unscored | Unscored | 11.96 s |
| Repeat 75 | Screened | Unscored | Unscored | Unscored | 12.34 s |

Greedy subtracts quantities before validating later requests and raises
when a reservation should return false. Sample 73 subtracts from its
temporary aggregate and leaves actual stock unchanged even on success.
The fenced seed 74 and seed 75 programs were syntactically valid. The
frozen screen rejected their type-name expression. The separately
reviewed exact-source grades were **2/10 and 2/18** for seed 74 and
**2/10 and 3/18** for seed 75. The original dispositions remain
recorded. Both sampled functions mutate stock too early, and the
second response to seed 75 matched bytes.
[Exact-source diagnostic and isolated receipts](2026-12-16-qwen35-q6-inventory-exact-screen-diagnostic.json)

The same b13016 CPU binary, single 2K slot, four threads, reasoning off,
CPU q8_0 K/V, 512-token reply cap, sampler and deadlines applied to both
precisions. Every Q6 case reproduced its matched Q4 vector of 167
input tokens. The only engine arguments that differed were the weight
path and the displayed model alias. The tests ran serially at different
host loads. Q6's observed range was 10.82 to 16.86 seconds, versus 8.00
to 14.70 seconds for Q4. Peak working set was **0.738 GiB** for Q6 and
**0.638 GiB** for Q4. Available physical RAM on Q6 stayed at or above
**3.989 GiB**, and available commit stayed at or above **4.552 GiB**.

On this task, retain Q4 as the stronger compact result. The model still
needs the larger coding suite, live editor evidence and other precision
arms. Qwen4 Q4 and Qwen2.5-Coder 14B Q4 retain their earlier 18/18
carried-stock results.
[Current coverage](2026-12-16-experiment-tables-qwen35-q6-bounded-inventory-v1/index.md) · [Adoption](2026-12-16-qwen35-q6-bounded-inventory-adoption.json)
