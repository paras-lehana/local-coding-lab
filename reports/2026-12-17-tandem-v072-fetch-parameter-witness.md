# Tandem fetch settings on three Windows routing traces

Two independently built copies of the existing Windows CPU fixture returned
identical output for eight settings. The embedded policy source is byte
identical in Tandem v0.7.0 and the staged v0.7.2 release. Each case checks
that every required expert is accounted for through a cache hit, upload or
CPU dispatch. There were 16 owned processes, no inference requests and no
expert substitutions or rank skipping. Peak owned commit was 1.848 MiB.

| Setting | Hot set with scans, hits / 640 | Shifted set, hits / 800 | Uniform trace, hits / 640 | Uniform uploads | Uniform CPU dispatches |
|---|---:|---:|---:|---:|---:|
| Default | 312 | 632 | 156 | 167 | 317 |
| Explicit `0.7,4,1,0` | 312 | 632 | 156 | 167 | 317 |
| Faster decay `0.35,4,1,0` | 254 | 632 | 195 | 163 | 282 |
| Slower decay `0.95,4,1,0` | 312 | 630 | 23 | 169 | 448 |
| Decay every call `0.7,1,1,0` | 234 | 632 | 177 | 163 | 300 |
| Decay every 16 calls `0.7,16,1,0` | 312 | 632 | 28 | 174 | 438 |
| Minimum usage 2 `0.7,4,2,0` | 312 | 628 | 152 | 159 | 329 |
| Admission margin 2 `0.7,4,1,2` | 337 | 635 | 5 | 105 | 530 |

Faster decay increased uniform-trace hits by 39 and reduced CPU dispatches
by 35 compared with default. On the hot-set trace it lost 58 hits and added
29 uploads. A margin of 2 raised hot-set hits from 312 to 337 while moving
290 distinct misses to CPU dispatch. Under default they were dispatched by
upload or already resident. This is a reason to record hit rate, upload
count and CPU dispatch count together in the weighted run.

Use the runtime's automatic defaults first on the matched model workload.
Trial `0.35,4,1,0` separately at a fixed CPU/GPU share if the real trace
shows churn. Setting `LLAMA_MOE_FR` also disables the runtime's automatic
margin selection. Keep an explicit-default arm when isolating the effect of
decay from that switch. These results establish planner behavior on the
authored traces. Actual wall time and answer accuracy require inference.

The first controller recorded a successful baseline process, then stopped
while collecting it because successful Jobs omit the optional stop reason.
The resumed controller reused that exact receipt and reproduced its output
on the other binary. All 16 owned process receipts verified clean closure.

[Exact receipts and planner counters](2026-12-17-tandem-v072-fetch-parameter-witness.json) ·
[Earlier fetch/LRU controls](2026-12-15-tandem-v070-windows-cache-policy.md) ·
[Full build checkpoint](2026-12-17-tandem-v072-configure-ram-stop.md)
