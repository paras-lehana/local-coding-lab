# Bonsai PQ2_0 completes the four-source coding task at batch 64

Raising the CPU batch and microbatch from 16 to 64 let PQ2_0 complete
the unchanged four-source task in **1,149.83 seconds**. Its raw Python
matched both earlier Bonsai answers byte for byte and passed **6/6**
independent behavior groups. It completed about 50 seconds before the
frozen deadline. [Native output and WASI grade](2026-12-17-bonsai-pq2-batch64-four-source-native.json) ·
[Earlier two complete replies](2026-12-17-bonsai-stockq2-four-source.md)

| PQ2_0 on the same Prism CPU build | Batch and microbatch 16 | Batch and microbatch 64 |
|---|---:|---:|
| First visible code | 436.17 s | 396.91 s |
| Terminal response | Deadline at 1,200 s | 1,149.83 s |
| Visible Python characters | 952 of the matching prefix | All 965 |
| Frozen behavior | Ungraded | 6/6 |
| Native CPU compute buffer | 9.06 MiB | 36.25 MiB |
| Lowest sampled available RAM | 3.75 GiB | 3.43 GiB |
| Lowest sampled available commit | 7.67 GiB | 7.31 GiB |

Each run used a fresh model process, one 4K CPU F16 KV slot, four threads,
a 2.5 GiB working-set cap and zero draft proposals. The rendered request
and token vector matched at 501 prompt tokens. Batch 64 processed the
prompt at 1.26 tokens/s and decoded at 0.283 tokens/s.
Both profiles allocated 256 MiB of attention KV. The batch-64 Job closed
and the reviewed Windows event history stayed unchanged.
[Earlier incomplete attempt](2026-12-17-bonsai-pq2-four-source.md) ·
[Append-only comparison table](2026-12-17-experiment-tables-bonsai-pq2-batch64-four-source-v1/index.md)

For this machine, the measured gain is **39.27 seconds to the first code**
and a complete answer inside the same deadline. The match shows the three
packings can solve this task, with one prompt and different runtime or
drafting conditions across packing families. It gives no broader precision
ranking. The batch-128 and verified draft controls remain queued, along
with a longer prompt and a real changed-policy editor save.
[Next Bonsai controls](../docs/tasks/2026-12-11-december-article-review/2026-12-17-bonsai-packing-rotation.md#pq2_0-coding-and-tuning-sequence)
