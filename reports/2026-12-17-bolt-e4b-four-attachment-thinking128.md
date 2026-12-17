# Bolt E4B keeps all six merge passes with bounded reasoning

Both Bolt E4B Q4_K_M conditions delivered raw Python and passed **6/6**
independent behavior groups. Turning on reasoning with a native 128-token
budget added **134.07 seconds** to this task. The thinking-off configuration
remains the faster observed choice for this four-file merge.

| Same four source files | Thinking off | Thinking on, cap 128 |
|---|---:|---:|
| Actual input tokens | 539 | 541 |
| First visible content | 10.73 s | 180.42 s |
| Total wall time | 379.70 s | 513.77 s |
| Completion tokens | 320 | 390 |
| Native decode | 0.865 tok/s | 0.774 tok/s |
| Exact raw Python behavior | 6/6 | 6/6 |

Both used one 4K CPU slot, F16 K/V, the same 2 GiB resident limit, the same
2,048-token reply cap and the same 1,200-second deadline. The exact source
bytes, seed and sampling stayed fixed. The runtime logged activation of the
128-token budget and emitted 432 reasoning characters in the separate
reasoning field. The streamed reply and native usage agreed on completion.
The reasoning arm started with 7.40 GiB available physical RAM and 10.36 GiB
commit headroom. Its lowest sampled values were 4.18 and 8.44 GiB. The owned
Job and process exited and the tracked Windows event snapshots matched.

The larger reasoning allowance remains a useful candidate for a harder
held-out task that distinguishes the two configurations. This experiment
measures implementation from supplied files. Continue file discovery,
retained context and a saved edit remain separate tests.

## Deeper overlap diagnostic

The same two raw implementations passed the value and copy-isolation checks
at depths 16, 48 and 96. Each repeated a full subtree copy at every recursive
overlap and made the same **478**, **3,726** and **14,358** candidate Python
calls at those depths. That growth is consistent with quadratic copying on
this single-child input shape. It is a separate post-review diagnostic, with
both original 6/6 grades preserved.
[Pinned WASI call-count diagnostic](2026-12-17-bolt-e4b-four-attachment-nested-copy-diagnostic.json)

[Thinking-off reference and exact grade](2026-12-17-bolt-e4b-four-attachment-implementation.md) ·
[Native 128-token comparison and isolated result](2026-12-17-bolt-e4b-four-attachment-thinking128-native.json) ·
[Ledger adoption](2026-12-17-bolt-e4b-four-attachment-thinking128-adoption.json)
