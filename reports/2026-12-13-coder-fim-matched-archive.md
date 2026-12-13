# Qwen2.5-Coder raw insertion comparison

**Follow-up.** Both exact original assemblies have since been tested in
isolated Python guests. Each passed **4/10** on the held-out equality
cases. [Isolated follow-up](2026-12-14-coder-fim-isolated-equality.md)

The 7B and 14B deployments received **the same 83 native prompt tokens**
on the frozen stable-unique task. Their raw request bodies differed only
in the model alias. The 14B insertion adds one final line feed. Both
assemble into the same Python syntax tree and have the same **6/11**
isolated outcomes. Five groups raised errors on unhashable inputs.
The exact captured replies, original isolated receipts, and per-group
outcomes are pinned in the evidence file.
[Exact comparison](2026-12-13-coder-fim-matched-archive.json)

| Deployment | Slot capacity | Output tokens | Native prefill | Native decode | Whole nonstream request | Frozen behavior |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-7B Q4_K_M, GPU5 and CPU q8_0 KV | 16,384 | 36 | 3.51 s | 8.30 s | 11.88 s | 6/11 |
| Qwen2.5-Coder-14B Q4_K_M, CPU and CPU q8_0 KV | 4,096 | 37 | 13.03 s | 19.25 s | 32.33 s | 6/11 |

These are cold observations of two deployments. The context capacity,
runtime and GPU placement differ. Both endpoints returned the insertion
as a single response. Time to first visible suggestion and accepted
edits in an editor still need measurement.
[7B native receipt](2026-12-04-qwen25-coder7-fim.json) ·
[14B native receipt](2026-12-07-qwen25-coder-14b-q4-k-m-cpu-fim.json)

## Equality diagnostics for the next insertion test

Ten new checks compare original-object identity using a one-pass iterator.
The maintainer-authored reference implements the frozen equality rule and
passes **10/10**. A maintainer-authored implementation of the same set
algorithm as the two archived replies passes **4/10**. The separate bucket
for unhashable values also passes **4/10**, with a different error pattern.
These diagnostic scores come from the authored functions. The original
model replies keep their 6/11 isolated grade.
[Reusable checks](../benchmarks/checks/fim_equality_v1.py)

| Held-out property | Set algorithm | Separate bucket |
|---|---|---|
| Numeric aliases, unequal values with equal hashes, literal Unicode paths | All three pass | All three pass |
| Tuple containing an unhashable list | TypeError | Pass |
| Equal bytes and bytearray, both input orders | TypeError | Keeps both originals |
| Equal sets and frozensets, with a new mutable set later | TypeError | Keeps both equal values |
| A frozenset followed only by its equal mutable set | Pass | Keeps both originals |
| Repeated reference to the same NaN | Suppresses one occurrence | Suppresses one occurrence |

The frozen reference explicitly compares with Python equality. In that
contract a value can compare equal across the hashable and unhashable
categories, and NaN compares unequal even to itself. A fast path must
preserve the same first objects and ordering. For a future FIM reply,
stage the additional check file as a separate isolated `behavior_checks.py`
run against the unchanged candidate. Preserve the original eleven groups
in their own result. Test a second unseen insertion and record the actual
prefix, suffix, first visible suggestion and accepted diff in the editor
before choosing either deployment for autocomplete.
