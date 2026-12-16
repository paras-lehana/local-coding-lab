# Qwen3 Q4 and Q8 on the matched inventory seed cohort

One Q4 seed improved the carried-balance score from Q8's **3/18** to
**9/18**. The other Q4 trials passed **3/18** each, so both quants have
a carried-balance median of **3/18**. No reply met the raw source-only
contract. Each closed function was reviewed in the isolated WASI grader.

| Condition | Q4 frozen | Q8 frozen | Q4 carried balances | Q8 carried balances |
|---|---:|---:|---:|---:|
| Greedy, seed 73 | 2/10 | 6/10 | 3/18 | 3/18 |
| Temperature 0.3, seed 73 | 4/10 | 2/10 | **9/18** | 3/18 |
| Temperature 0.3, seed 74 | 2/10 | 2/10 | 3/18 | 3/18 |
| Temperature 0.3, seed 75 | 2/10 | 2/10 | 3/18 | 3/18 |
| Exact seed-75 repeat | 2/10 | 2/10 | 3/18 | 3/18 |

All five Q4 trials used the same **164 input tokens** as their Q8 matches,
the same b11838 CPU-only executable, a 2K slot and q8_0 K/V in RAM.
The request bodies differed only by the alias for the selected weights.
Native terminal telemetry matched the Q8 sampler settings on every pair.
The repeated Q4 seed-75 answer matched its first answer byte for byte.
Q4's portable artifact, its previously qualified CPU shape and the exact
runtime and prompt pins were checked before dispatch. The Q4 handoff kept
its separate 4.75 GiB physical and available commit entry floors.

The Q4 seed-73 result initialized an aggregate, but failed to check
aggregate demand against available stock. It also admitted Boolean and
floating-point amounts. Every run preserved the caller's request list in
the carried suite. This leaves the central inventory problem open because
stock and return values still diverged. Four of the five Q4 replies scored
2/10 on the frozen suite. The same correct control passed 10/10 frozen
and 18/18 carried checks. All five Q4 native scopes shared one bounded Job,
which closed with unchanged tracked Windows events.

[Exact Q4 evidence and guest seals](2026-12-16-qwen3-q4-inventory-matched-seeds-native.json)
? [Matched Q8 cohort](2026-12-16-qwen3-q8-inventory-seeds-native.md)
? [Canonical adoption](2026-12-16-qwen3-q4-inventory-matched-seeds-adoption.json)
