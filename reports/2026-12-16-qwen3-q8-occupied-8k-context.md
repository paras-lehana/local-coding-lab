# Qwen3 0.6B Q8_0 at 8,201 input tokens

The 8K cold and repeated requests each returned all **7 facts** and **4 of 6
citations**. The responses were byte-identical. Both omitted the `archiveTag`
citation and attributed `enabled` to the end policy instead of the region
policy. The 4K run cited `enabled` correctly and also omitted the `archiveTag`
citation. [Exact 8K stream grades](2026-12-16-qwen3-q8-occupied-8k-context.json) · [4K comparison](2026-12-16-qwen3-q8-occupied-4k-context.md)

| Turn | Input tokens | Reused tokens | First visible | Full reply |
|---|---:|---:|---:|---:|
| Cold | 8,201 | 0 | 349.86 s | 375.33 s |
| Identical repeat | 8,201 | 8,200 | 0.30 s | 26.05 s |
| Changed middle rule | 8,201 | 4,004 | No visible text | Deadline at 172 s |
| Source omitted | — | — | — | Unsent in this Job |

The edited request reused the entire **4,004-token** common prefix. At its last
native progress record it had processed **3,072** of the **4,197** fresh tokens,
with **1,125** still to process. That leaves its answer ungraded. The cold
request and repeat used most of the 600-second Job before the edit started.
[Native progress and request deadlines](2026-12-16-qwen3-q8-occupied-8k-context.json)

The model, runtime, 16,384-token CPU slot and `q8_0` K/V flags matched the 4K
run. Cold prefill rose from **96.70 to 349.77 seconds** in these two runs. The
server logged the same **952 MiB** KV allocation. Whole-process peaks were
**1.596 GiB resident** and **1.046 GiB private commit**. RAM use stayed close to
the 4K values while latency grew. These process measurements include weights,
KV and runtime buffers.

## Focused changed-rule follow-up

The first follow-up returned exact `UNKNOWN` on source omission. Its primer
evaluated and cached 4,004 token IDs, then emitted one token despite
`n_predict=0`. The zero-token assertion stopped the worker before it sent the
edited question. [First follow-up receipt](2026-12-16-qwen3-q8-8k-zero-primer-probe.json)

The second follow-up explicitly requested one primer token. It processed all
**4,004** prefix tokens in **90.78 seconds**, then sent the same full 8,201-token
edited question. The server reported **4,004 cached tokens** and evaluated the
4,197-token suffix before returning the changed rule. The full edited reply
took **272.45 seconds** after priming, with **7/7 facts** and **4/6 citations**.
The independent omission again returned exact `UNKNOWN` in **0.44 seconds**.
[Verified follow-up and per-request timing](2026-12-16-qwen3-q8-8k-edit-prefix.json)

All three CPU Jobs preserved the reviewed Windows event inventory and released
their owned processes. The 8K rung now has a result for each task across the
original and focused scopes. The original deadline remains in the ledger.
The 12K occupied-context rung and weighted model comparisons remain open.
