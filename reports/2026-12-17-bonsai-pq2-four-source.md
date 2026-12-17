# Bonsai PQ2_0 four-source coding at the frozen deadline

PQ2_0 began writing code at **436.17 seconds** and reached the
**1,200-second** cutoff before a terminal response. Its 952 visible
characters matched the first 952 of the 965-character Python answer
that the other two tested profiles completed and independently passed
at **6/6**. The PQ2_0 attempt remains ungraded. It emitted 209 visible
content events and the last arrived at 1,197.97 seconds.
[Exact partial stream and native closure](2026-12-17-bonsai-pq2-four-source-native.json) ·
[Completed Q2_0 and PTQ1_0 comparison](2026-12-17-bonsai-stockq2-four-source.md)

| Four exact source files, 501 input tokens | First visible | Terminal time | Behavior |
|---|---:|---|---|
| PTQ1_0, Prism with one proposal | 368.91 s | 789.98 s | 6/6 |
| Q2_0, upstream draft-free | **209.27 s** | 944.42 s | 6/6 |
| PQ2_0, Prism draft-free | 436.17 s | Deadline at 1,200 s | Ungraded |

The PQ2_0 run used one 4K slot, CPU F16 KV, four threads and batch and
microbatch 16 with a 2.5 GiB resident cap. The workstation stayed above
3.75 GiB available physical RAM and 7.67 GiB available commit. The owned
Job closed and its reviewed Windows event records stayed unchanged.
PQ2_0 led the three same-Prism greetings, while the larger call spent
more than seven minutes on prefill and the first visible text. The
next diagnostic holds its packing and runtime fixed while changing the
effective prefill batch.
[Same-Prism greeting comparison](2026-12-17-bonsai-prism-three-packing.md) ·
[Batch and drafting test sequence](../docs/tasks/2026-12-11-december-article-review/2026-12-17-bonsai-packing-rotation.md#pq2_0-coding-and-tuning-sequence)
