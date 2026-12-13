# Isolated equality checks on two archived FIM completions

**Qwen2.5-Coder 7B and 14B each passed 4/10**. Their exact fill-in-the-middle
outputs assemble into the same Python syntax tree. Both use a set to track
seen values. The 14B insertion adds one final line feed. Each archived
assembly ran in its own mount-free Python guest. The earlier **6/11** frozen
scores retain their original evidence. [Exact inputs and results](2026-12-14-coder-fim-isolated-equality.json)

| Held-out case | 7B Q4 GPU5 | 14B Q4 CPU |
|---|---|---|
| Equality among bool, integer and float aliases | Pass | Pass |
| Distinct values with equal hashes | Pass | Pass |
| Tuple containing a list | TypeError | TypeError |
| Bytes followed by its equal bytearray | TypeError | TypeError |
| Bytearray followed by its equal bytes | TypeError | TypeError |
| Frozen set followed by mutable sets | TypeError | TypeError |
| Mutable set before its equal frozen set | TypeError | TypeError |
| Frozen set followed only by its equal mutable set | Pass | Pass |
| Repeated reference to the same NaN | 2 results, expected 3 | 2 results, expected 3 |
| Literal Unicode paths | Pass | Pass |

The authored direct-equality implementation passed **10/10**. The
authored set control reproduced **4/10**. Each observed case checks
both order and identity of the returned original objects. The two model
answers came from the same 83 native prompt tokens and ran under different
native context capacities and GPU placements.

This task gives no correctness reason to choose the 14B deployment over
the 7B. A separate unseen insertion and time to first suggestion in the
editor are still open. Both exact weight files are currently absent from
the model directory. This review made zero new inference requests.
[Original comparisons and timings](2026-12-13-coder-fim-matched-archive.md) · [Matrix adoption](2026-12-14-coder-fim-equality-matrix-adoption.json)
