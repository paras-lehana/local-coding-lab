# HotRod Qwen4 shard progress and Windows KV sizing

The read-only Job verified the **4,897,230,240-byte** third shard
against its published SHA-256 in **4.531 s**. A resource guard stopped
the Job during the second-shard read. Windows confirmed the Job was
empty at **16.079 s**, with **23.87 MiB** peak Job commit. Shards one and
three now have fresh full-file matches. Shard two retains its original
verified acquisition and needs the fresh read. The new observer
checks the retained third-shard identity and reads only shard two.
It waits for **3.70 GiB available RAM and 13.00 GiB available commit**,
keeping the existing running floors and LFM3 priority.
[Sealed shard and sizing evidence](2026-12-14-hotrod-qwen4-readiness-and-kv-budget.json)

The Windows event comparison preserved all **72** previously reviewed
provider records. The current query returned **76** records, with the
same **25** stopping records and zero new stopping records. This is a
read-only history check. GPU recovery and model execution remain separate
qualifications.
[Reviewed CPU baseline](2026-12-10-lfm3-q4-cpu-post-watchdog-witness.json)

## What grows with context on this runtime

The installed model header describes **10** attention layers and **30**
recurrent layers. Its **515.31 MiB Q8_0 output head** is a separate
allocation from the weights' nominal Q4_K_M label and from the cache.
The recurrent state adds about **62.81 MiB** independent of the context
length. The table below counts K and V payload, including quantization
scales. Alignment, the attention index, RoPE, model weights and
workspace buffers are additional.
[Pinned cache implementation](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/core/layer.cpp#L779-L825)
· [Pinned recurrent state sizing](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/core/session.cpp#L43-L78)

| Configured context | FP16 | INT8 | K8V4 | Q4_0 |
|---:|---:|---:|---:|---:|
| 2,048 | 40 MiB | 20.63 MiB | 15.94 MiB | 11.25 MiB |
| 16,384 | 320 MiB | 165 MiB | 127.50 MiB | 90 MiB |
| 32,768 | 640 MiB | 330 MiB | 255 MiB | 180 MiB |
| 65,536 | 1,280 MiB | 660 MiB | 510 MiB | 360 MiB |
| 131,072 | 2,560 MiB | 1,320 MiB | 1,020 MiB | 720 MiB |

The first HotRod run keeps its **2K INT8 KV in VRAM**. On this Windows
build, optional streaming creates a pinned RAM copy for the full
configured context at startup. The occupied tokens increase as the
session receives text. The host copy already has space for the full
window. On a reported **10 GiB** GPU, the automatic policy selects
**28,672 resident positions per attention layer** and considers
streaming from **57,344** configured positions. With the Windows
**2,560 MiB** reserve, the policy checks for approximately **3.14 GiB**
available RAM at 64K INT8 and **3.79 GiB** at 128K INT8. These are
the cache policy's checks. The full model has additional memory
requirements, and native admission uses its own floors.
[Pinned automatic policy](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L4999-L5047)

For the long-context comparison, keep INT8 as the first control and
measure total memory before loading, after readiness, and after cold,
repeated and edited requests. Try K8V4 and Q4_0 under the same source
delivery and score exact rule retrieval and saved code. Each setting
requires native results before it can change the model ranking.
