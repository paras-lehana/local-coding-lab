# Qwen3 0.6B Q8_0 with F16 and Q8 attention cache

Changing only the CPU attention cache from Q8_0 to F16 increased its
**2K slot allocation from 119 MiB to 224 MiB**. Four of five F16 replies
scored 6/10 on the original inventory checks, up from one of five at Q8.
The median moved from **2/10 to 6/10**. Both formats scored **3/18 on
every carried-inventory holdout**. The unchanged functions still failed
to handle mixed or repeated inventory reservations reliably.
[Exact stream and guest evidence](2026-12-16-qwen3-q8-inventory-f16-kv-native.json) · [Original Q8 cache cohort](2026-12-16-qwen3-q8-inventory-seeds-native.md)

| Request | Frozen Q8 | Frozen F16 | Carried Q8 and F16 | Q8 seconds | F16 seconds |
|---|---:|---:|---:|---:|---:|
| Greedy seed 73 | 6/10 | 6/10 | 3/18 | 9.78 | 10.83 |
| Sample seed 73 | 2/10 | 6/10 | 3/18 | 8.13 | 18.88 |
| Sample seed 74 | 2/10 | 2/10 | 3/18 | 8.86 | 22.07 |
| Sample seed 75 | 2/10 | 6/10 | 3/18 | 9.84 | 11.02 |
| Exact repeat of seed 75 | 2/10 | 6/10 | 3/18 | 8.70 | 10.86 |

Each pair used the same Q8_0 weight file, CPU build, 164 input IDs,
rendered sampler, 512-token output allowance and cold prompt-cache
setting. Both arms produced source fenced in Markdown and naturally
stopped before the cap. The replies differed across formats in all five
pairs. The F16 seed-75 repeat was byte-identical to its first F16 reply.
The repeat provides a repeatability check and contributes one row to
the displayed median.

With F16, the sampled model working set peaked at **0.882 GiB** versus
**0.780 GiB** with Q8. The command changes cover both key and value
precision, so this pair leaves their individual effects open. The
configured 2K slot reserved the cache allocation for a **164-token**
request. This result supports keeping cache precision in a matched
coding comparison and keeping a separate long-history test before
choosing settings for the larger model. The F16 Job ended empty and the
tracked Windows event history matched before and after.
