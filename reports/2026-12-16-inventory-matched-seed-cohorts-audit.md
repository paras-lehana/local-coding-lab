# Inventory bug fix across matched sampling seeds

The QAD follow-up subsequently completed. Its carried-stock results were
13/18, 13/18 and 9/18 on seeds 73, 74 and 75.
[QAD follow-up and corrected sampler records](2026-12-16-lfm3-qad-inventory-matched-seeds-native.md)

**The best compact score varied by seed.** Qwen3.5 0.8B Q4_K_M reached
8/18 carried-stock checks at seed 74 and 0/18 at seeds 73 and 75. Qwen3
0.6B Q8_0 returned 3/18 at all three sampled seeds. LFM3 QAD has a
stronger single result at 13/18. Its remaining two seeds are registered
using the same prompt, sampler, reasoning budget and reply allowance.

| Deployment | Seed 73 | Seed 74 | Seed 75 | Median | Complete replies out of five |
|---|---:|---:|---:|---:|---:|
| Qwen3 0.6B Q8_0 | 3/18 | 3/18 | 3/18 | 3/18 | 5 |
| Qwen3.5 0.8B Q4_K_M | 0/18 | 8/18 | 0/18† | 0/18 | 5 |
| Qwen3.5 0.8B Q6_K | 1/18 | 2/18† | 3/18† | 2/18 | 5 |
| Qwen3.5 0.8B Q8_0 | 0/18 | 2/18† | 0/18† | 0/18 | 5 |
| LFM3 1.7B Q4_K_M, 512-token arm | Capped | Capped | Capped | — | 0 |

† The frozen evaluator screened these replies on a type-name expression.
The published exact-source diagnostic computed the behavior grade for the
same unmodified function with a limited exception for that expression.
The original screen outcomes remain in the ledger. The median summarizes
three sampled replies for this task only. Each group also ran a greedy
control and repeated seed 75 exactly. All four completed groups reproduced
their own seed-75 visible text, and every completed reply used a fence
despite the raw-source instruction.

The audit checked the actual archived request bodies, response files,
stream hashes and closed Windows Job receipts for 25 attempts. It verified
that the sampled payloads change only the seed within each group. All
five groups used the same frozen task text. Qwen3 and LFM3 use different
runtime or cache recipes from the matched Qwen3.5 quant trio. The audit
read 161 sealed attempt parts and linked the 25 target records to their
published evidence. The graded archive added no native model requests.
[Exact cohort and ledger verification](2026-12-16-inventory-matched-seed-cohorts-audit.json)

For LFM3 QAD, seed 74 already completed with a verified 128-token
reasoning budget and a 1,024-token reply allowance. The next two requests
change only its seed. The observer waits for the Qwen3 16K read-only scope
to close and preserves the weighted queue's priority. The original 4.75 GiB
available RAM and commit entry floors and the 1.25 GiB Job limit still apply.
[QAD seed-74 result](2026-12-16-lfm3-qad-inventory-verified-effort-native.md)
· [Seeds 73 and 75 registration](2026-12-16-lfm3-qad-inventory-matched-seeds-registration.json)
