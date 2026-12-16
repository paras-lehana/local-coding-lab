# Compact Inkling Mini at 4K with 128 and 512 reasoning tokens

Increasing the reasoning budget from 128 to 512 changed the SQL and
increased elapsed time by **206.64 seconds**. Both replies passed
**0/20** frozen interval-merge checks.

| Reasoning budget | Cold input | First visible | Wall time | Total output | Behavior |
|---|---:|---:|---:|---:|---:|
| 128 | 137 | 80.31 s | 125.02 s | 238 | 0/20 |
| 512 | 137 | 251.92 s | 331.66 s | 683 | 0/20 |

The two native receipts matched on rendered text SHA-256 and the
137-token count. The complete request payload matched. The offline
follow-up reproduced both render receipts and recovered the exact
token vector. [Input reconstruction](2026-12-17-strata-233-inkling-exact-prefix-registration.md) The launch arguments differed only by the reasoning
budget. Both runs used native minimal effort and a 2,048-token output
budget. Both stopped after complete raw SQL and had actually exhausted
their respective reasoning budgets. The 512-token answer computes a
running maximum that includes the current interval. Since the current
end exceeds its start on every valid row, the connection condition
is always true, which merges disjoint spans for each resource.
The isolated SQLite evaluator reproduced 20/20 on the positive control
and 0/20 on the negative and portable controls.

The 4K F16 attention allocation remained **328 MiB** and recurrent
state remained **3.66 MiB**. The 512-token run sampled 1.500 GiB
maximum process working set and 1.022 GiB private memory. Windows
available physical RAM and commit reached minima of 6.096 and
10.574 GiB. The owned Job exited cleanly, with unchanged tracked
Windows events.

This test used one deterministic input. Keep the 512-token budget
as a recorded result for this fixture. Qwen4 keeps first priority
for the changed-rule save workflow. The next Bonsai fallback matches
the 512-output-token and 1,200-second TTL/LRU request with drafting off.

[Native 512-token evidence](2026-12-17-inkling32-compact-4k-frozen-sql-cap512-native.json) ·
[Original cap128 baseline](2026-12-17-inkling32-compact-frozen-sql.md) ·
[2K memory fallback](2026-12-17-inkling32-compact-2k-frozen-sql-cap128.md) ·
[Ledger seal](2026-12-17-inkling32-compact-4k-frozen-sql-cap512-adoption.json)
