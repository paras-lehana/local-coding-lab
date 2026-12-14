# A shared GGUF mapping slows parallel unbuffered expert reads

On this Windows PC, holding a **4 KiB view of the same shard** made a
48-wide batch of unbuffered reads **2.16–2.34× slower** than bare and
different-shard controls. The effect reproduced in both test orders.
Keep the expert route fixed in the first full-model lookup comparison.
If a later profile uses unbuffered experts, measure it separately with
each lookup placement.

| Request depth | Bare shard | Different shard mapped | Same shard mapped |
|---|---:|---:|---:|
| 1 | 23.83 ms | 20.74 ms | 20.39 ms |
| 48 | 6.10 ms | 6.20 ms | 13.82 ms |

Each cell is the median of two runs over the same **48 nonoverlapping
512 KiB windows**. The two depth-48 same-shard runs took 13.60 ms and
14.04 ms. Both exceeded the pre-registered 25% penalty threshold
against their corresponding bare and sibling-shard controls.

The windows lie inside 48 different expert projections in the installed
Qwen4 Q4_K_M lookup shard. The harness used the same Windows unbuffered
and overlapped read flags as HotRod's expert path. It timed the request
and completion interval separately from file open and byte validation.
The three view conditions used fresh processes. A buffered read of all
24 MiB provided the independent byte fingerprint. All twelve measured
jobs reproduced it and closed empty. The lab left the Windows file
cache under normal management.

## Existing NTFS hardlink control

The later depth-48 control used the existing pack aliases. The alias
that resolves to the same file produced **17.27 ms** and **13.62 ms**
across the two orders, **2.49×** and **2.34×** their paired bare reads.
The original same-file path produced **17.61 ms** and **14.35 ms**.
The sibling alias took **6.86 ms** and **7.49 ms**. Its second run was
**28.7%** above bare, outside the pre-registered 25% control tolerance,
so this follow-up missed the combined decision rule. The same-file
alias still showed the slowdown in both orders. Treat a hardlink as
the same backing file when planning a separate lookup placement.
[Eight alias runs and both paired decisions](2026-12-14-hotrod-windows-expert-shard-alias.json)

The direct-and-mapped lookup comparison measures a separate phase. Its
benefit can coexist with a same-shard penalty on parallel expert reads.
Run the first weighted comparison with the already planned mapped
expert route. For a subsequent unbuffered expert comparison, hold
the inputs and expert placement fixed, compare lookup placement,
and log expert I/O and full request time alongside correctness.
This test leaves the actual model and editor results open.

[Exact offsets and timing receipts](2026-12-14-hotrod-windows-expert-shard-overlap.json) ·
[Windows read witness](../experiments/strata/hotrod_windows_expert_reads.cpp) ·
[Lookup-only comparison](2026-12-14-hotrod-qwen4-mapped-lookup.md)
