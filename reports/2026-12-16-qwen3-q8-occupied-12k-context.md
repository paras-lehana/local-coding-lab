# Qwen3 0.6B Q8_0 at 12,249 input tokens

All four requests finished in one CPU Job. The three source-backed answers had
**7/7 facts** and **4/6 citations**. The edited answer used the new rule. The
omission control returned exact `UNKNOWN`. The source answers repeated the 8K
field-level failures. At 12K they cited `docs/policy/start.md` for
`enabled` and omitted the `archiveTag` citation. The 8K replies had cited
`docs/policy/end.md` for `enabled`. Each parsed as JSON and failed the
full schema. [Exact citation comparison](2026-12-16-qwen3-context-citation-attribution.md)
[Exact native requests, grades and handoff](2026-12-16-qwen3-q8-occupied-12k-context.json)

| Turn | Input tokens | Reused tokens | First visible | Full reply |
|---|---:|---:|---:|---:|
| Cold | 12,249 | 0 | 872.94 s | 911.03 s |
| Identical repeat | 12,249 | 12,248 | 0.36 s | 37.88 s |
| Changed middle rule | 12,249 | 6,028 | 664.58 s | 702.70 s |
| Source omitted | 57 | 0 | 0.42 s | 0.45 s |

The identical repeat returned the same answer byte for byte. The edited turn
reused exactly the unchanged prefix and evaluated **6,221 fresh tokens**.
The cold run's first progress entry at or above 4K was **4,176 tokens at
100.53 seconds**. It reached **8,192 at 363.61 seconds** and finished prefill
at **872.86 seconds**. The edit took **664.48 seconds of prefill** even after
preserving almost half of its input.

The same `b11838` CPU-only model configuration served the earlier 4K and 8K
cases. The server reserved **952 MiB** of CPU q8_0 K/V for its 16,384-token slot.
Whole-process peaks were **1.597 GiB resident** and **1.047 GiB private commit**.
The corresponding resident peaks at 4K and 8K were **1.595** and **1.596 GiB**.
Host available RAM stayed above **2.75 GiB** during 12K inference. The stable
process peaks cover the model and its cache, alongside other runtime buffers.
[4K measurements](2026-12-16-qwen3-q8-occupied-4k-context.md) · [8K measurements](2026-12-16-qwen3-q8-occupied-8k-context.md)

The 12K run used the previously reviewed 1,800-second Windows Job runner. It
finished and released the owned process in **1,660.78 seconds**. The Windows
event inventory remained unchanged. The previous weighted observer expired
immediately after being resumed, before the wrapper could confirm its live
status. Its natural terminal receipt showed zero prior dispatches. The
already-running standby verified that receipt and began admitting the same six
Qwen4, LFM3 and Qwen3.5 profiles in order.
[Verified standby handoff](2026-12-16-qwen3-q8-occupied-12k-context.json)
