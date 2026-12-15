# Qwen3 0.6B Q8_0 with 4K of actual context

The model returned **7/7 facts on all three source-backed turns**, including
the updated middle rule, and replied exactly `UNKNOWN` when the source was
omitted. Each source-backed answer omitted the `archiveTag` citation to
`docs/policy/end.md`. All three parsed as JSON and failed the complete schema.
[Native requests, exact structured grades and cleanup](2026-12-16-qwen3-q8-occupied-4k-context.json)

| Turn | Input tokens | Reused tokens | First visible | Full reply | Facts | Citations |
|---|---:|---:|---:|---:|---:|---:|
| Cold | 4,118 | 0 | 96.77 s | 111.73 s | 7/7 | 5/6 |
| Identical repeat | 4,118 | 4,117 | 0.19 s | 15.03 s | 7/7 | 5/6 |
| Changed middle rule | 4,118 | 1,963 | 70.11 s | 84.88 s | 7/7 | 5/6 |
| Source omitted | 57 | 0 | 0.36 s | 0.39 s | Exact `UNKNOWN` | — |

The repeat generated the same visible answer after processing one fresh prompt
token. The edited turn processed 2,155 fresh tokens and returned the new rule.
Decode stayed near 9 tokens/s on the three longer answers. Most of the change
in elapsed time came from prefill. This was a test of source text supplied in
the request. Tool discovery, a saved edit, and longer occupied context still
need their own results.

The `b11838` CPU-only build used one 16,384-token slot, CPU `q8_0` K and V,
four threads, batch and microbatch 16, reasoning off, and a 2.75 GiB working-set
cap. It reserved **952 MiB** for KV. The whole process peaked at **1.595 GiB
resident** and **1.045 GiB private commit**. Across request boundaries, the
working set stayed around 1.59 GiB. These process values cover the model,
KV, and runtime buffers. The native KV log reports allocated capacity.
[Earlier 1K run with the same slot settings](2026-12-04-qwen3-06b-q8-cpu-subset16k-context1k.json)

The earlier 1,022-token run in the same slot reserved the same 952 MiB
and peaked at **1.595 GiB resident** and **1.044 GiB private commit**. At
4,118 tokens, more of the configured slot was occupied while rounded process
peaks were almost unchanged. These snapshots do not isolate physical KV pages.

The first three scopes stopped before loading. The sequence included an
observer retry naming collision, a physical RAM recheck, and an initial Job
deadline above the launcher's 600-second limit. The final scope ran four
120-second cases under a 580-second Job cap. It admitted at 5.42 GiB physical
RAM available and 6.01 GiB available commit, exited cleanly, and preserved the
monitored Windows event inventory. The weighted serial observer resumed.

The matched result makes a repeat request practical on this compact profile.
For the instruction-heavy workflow, an answer still needs complete citations.
Qwen4 remains the measured leader for that workflow. The next occupied rungs
are 8K and 12K, with the older GPU and CPU measurements available for scoped
comparison. [Earlier cross-model context results](2026-12-13-archived-context-ladder-cross-profile.md)
