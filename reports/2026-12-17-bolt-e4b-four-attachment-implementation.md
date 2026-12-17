# Bolt E4B on the four-file merge implementation

Nemotron Bolt E4B Q4_K_M returned the complete requested Python file and
passed **all six isolated behavior groups**. The authored control passed
6/6 and the original buggy file passed 0/6. The unchanged Bolt reply
preserved the requested function signature and used raw Python.

| Profile on the same four supplied files | First visible | Total | Behavior |
|---|---:|---:|---:|
| Bolt E4B, CPU F16 4K, thinking off, 2 GiB resident | **10.73 s** | 379.70 s | 6/6 |
| Compact32 Inkling, CPU F16 3K, cap128, 1.5 GiB resident | 142.31 s | **315.09 s** | 6/6 |
| Bonsai PTQ1_0, CPU F16 4K, thinking off, MTP1, 3.5 GiB resident | 368.91 s | 789.98 s | 6/6 |

Bolt prefilled 539 tokens in 10.68 s and generated 320 tokens at
0.865 tokens/s. It decoded slowly enough that Inkling still finished
64.61 s sooner. The minimum sampled available RAM and Windows commit
were 3.762 and 8.738 GiB. These are API runs of model-specific profiles
with the same source files, 2,048-token reply cap and 1,200 s deadline.

The API stream returned a normal `stop` and final usage. The launcher
omitted the collector stop signal after saving that reply. The idle
benchmark server was then closed by verified process identity. The owned
Job receipt proves it emptied, and the monitored Windows event bytes
matched. The original controller reported a closeout error. The separate
auditor reassembled the unchanged terminal stream before scoring it.
The launcher now signals its worker closure on every exit path.

[Native wire evidence, isolated grade and closure](2026-12-17-bolt-e4b-four-attachment-implementation-native.json) ·
[Ledger adoption](2026-12-17-bolt-e4b-four-attachment-implementation-adoption.json) ·
[Inkling and Bonsai comparison](2026-12-17-inkling32-four-attachment-implementation.md)
