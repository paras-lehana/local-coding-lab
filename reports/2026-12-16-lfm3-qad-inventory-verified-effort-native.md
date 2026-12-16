# LFM3 1.7B QAD completes the budgeted inventory task

The seed-73 and seed-75 follow-ups now complete the matched sampling
cohort. Seed 73 repeated the 13/18 carried-stock score and seed 75 scored
9/18. The actual sampled settings of this seed-74 run are confirmed in
the follow-up and its ledger correction.
[Full three-seed comparison](2026-12-16-lfm3-qad-inventory-matched-seeds-native.md)

**QAD-Q4_0 finished in 23.56 seconds and scored 9/10 frozen and 13/18
carried-stock.** The reply still used a Python fence. It rejects invalid
quantities before making changes and aggregates duplicate SKUs. An
unknown SKU requested with quantity zero passes the availability check,
then raises a KeyError during the update. When another SKU was already
updated, that failure also violates atomicity.
[QAD native and isolated grading evidence](2026-12-16-lfm3-qad-inventory-verified-effort-native.json)

| Deployment | Native outcome | Whole request | Peak resident | Frozen and carried-stock |
|---|---|---:|---:|---|
| Q4_K_M with verified budget | Capped at 1,024 tokens | 61.72 s | 1.159 GiB | No completed reply |
| Q6_K with verified budget | Capped at 1,024 tokens | 77.72 s | 1.464 GiB | No completed reply |
| QAD-Q4_0 with verified budget | Natural stop at 361 tokens | 23.56 s | 1.109 GiB | 9/10 and 13/18 |

The three budgeted requests used the same 170-token vector, seed 74,
b13016 runtime, one 2K CPU slot, F16 K/V and an observed 128-token forced
end to reasoning. QAD's first visible content arrived in **10.46 s**
after **503 reasoning characters** were returned separately. The Q6
profile used a 1.50 GiB resident cap and the Q4/QAD profiles used
1.25 GiB. All used the verified 1.25 GiB Job commit cap. All Jobs
closed with matching monitored Windows event inventories and new
weighted-queue samples.

The truncated Q6 reply contained one complete function inside a
closed Python fence. The unchanged extracted draft also scored
**9/10 frozen, 13/18 carried and 16/18 reset**. This is an archived
draft score. The Q6 whole reply retains its output-limited
classification. Q4's complete draft had an earlier mutation bug
and a missing success return. A separate exact-source diagnostic
for its type-name expression produced **6/10 frozen and 3/18
carried**, while the original evaluator screened the draft.
[Draft selection and WASI receipts](2026-12-16-lfm3-inventory-budgeted-draft-audit.json)

QAD is the only one of these three runs to deliver a completed answer
on this budgeted fixture. It warrants a matched six-source
continuation. This one seed and task leave larger-model and editor
rankings unchanged.
[Q6 run](2026-12-16-lfm3-q6-inventory-verified-effort-native.md)
· [Q4 effort comparison](2026-12-16-lfm3-inventory-verified-effort-native.md)
· [Tables](2026-12-16-experiment-tables-lfm3-qad-inventory-verified-effort-v1/index.md)
· [Adoption](2026-12-16-lfm3-qad-inventory-verified-effort-adoption.json)
