# Qwen3.5 0.8B Q4 live qualification and coding handoff

13 December 2026 ? CPU-only qualification on Windows

Qwen3.5 0.8B Q4_K_M completed five native requests at 16,384 configured
context tokens, with four CPU threads, thinking off, CPU q8_0 K/V and a
2 GiB working-set cap. Load to readiness took **3.94 s**. Only the
largest supplied prompt reached **1,029 input tokens**. This was an
inline-source test with no file tools. [Exact requests, stream hashes and measured settings](2026-12-13-qwen35-0p8b-q4-live-qualification.json)

| Request | Input tokens | First visible | Complete | Exact facts | Exact path citations |
|---|---:|---:|---:|---:|---:|
| Bare greeting | 13 | 0.125 s | 0.437 s | ? | ? |
| Cold source packet | 1,029 | 5.391 s | 12.937 s | 7/7 | 0/6 |
| Repeat source packet | 1,029 | 5.938 s | 12.375 s | 7/7 | 0/6 |
| Changed middle source | 1,029 | 34.157 s | 77.641 s | 7/7 | 2/6 |
| Source and history omitted | 57 | 6.343 s | 6.422 s | Exact `UNKNOWN` | ? |

The repeat returned byte-identical text. The cold and repeat answers put
the source values in the citation fields. The middle edit recovered the
changed value but returned four paths with appended anchors, which the
exact-path check rejects. All three source answers met the JSON shape
and fell short of a strict grounded-source pass. Native counters show
zero reused prompt tokens on all five requests, including the repeat
with `cache_prompt=true` under this launch's zero-checkpoint policy.

The runtime logged **102.00 MiB** for CPU KV, **19.27 MiB** for recurrent
state and **497.39 MiB** for mapped weights. Peak sampled working set
was **0.726 GiB** and peak private memory **0.454 GiB**. These process
measures overlap and have different meanings. Device VRAM readings
reflect the entire PC. The owned Job emptied, the process exited, and
the monitored Windows event inventory matched before and after.

The next coding worker declined at **5.57 GiB** available RAM against
the unchanged **6 GiB** floor. Its preceding observer's two samples
were **6.57** and **6.59 GiB**. The worker created no native process
and sent zero model requests. The fresh bounded retry uses the original
three coding batches and twelve frozen prompts. A verified prelaunch
capacity dip returns that batch to admission sampling. Other failures
still require review. Actual file reads, vision, Indic and editor
tests remain open for this Q4 lane.
