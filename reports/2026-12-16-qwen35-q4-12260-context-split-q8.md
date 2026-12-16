# Qwen3.5 Q4 at 12,260 occupied tokens

At 12,260 input tokens, the exact repeat reused **12,256** and the changed
rule reused **6,016**. All three occupied-input sizes used **102 MiB of CPU
K/V** in one 16K slot. Cold wall time rose from **34.59 s to 161.77 s** while
peak process working set stayed near **0.786 GiB**.

| Occupied input | Cold | Exact repeat | Middle edit | Middle-edit tokens reused | K/V |
|---:|---:|---:|---:|---:|---:|
| 4,129 | 34.59 s | 5.97 s | 22.81 s | 1,951 | 102 MiB |
| 8,212 | 86.75 s | 7.77 s | 65.26 s | 3,992 | 102 MiB |
| 12,260 | 161.77 s | 9.40 s | 102.12 s | 6,016 | 102 MiB |

The native checkpoint sat just before the first changed token at index 6,034.
The cold, repeat, edited and omitted answers at 12,260 matched the corresponding
8,212-token answers byte for byte. All supplied-source turns scored **7/7**
facts. Exact citations scored **2/6** for cold and repeat and **0/6** after the
edit. The omitted-source answer was exact `UNKNOWN` again.

The model and launch command were fixed across all three rungs. The longest
rung allowed 165 seconds per response, up from 120, and the cold run used
161.77. Cold first visible text arrived at 152.58 seconds and repeated first
text at 0.21 seconds. The model used no CUDA layers. At least 4.06 GiB
physical RAM and 4.78 GiB commit remained during the run. The Job emptied,
the Windows event history matched, and the weighted observer resumed.

The experiment measures a larger occupied input within a fixed CPU allocation.
The next memory comparison needs different configured slot sizes. The next
grounding comparison needs actual retrieval, edited-file rereads and a saved
code change through the editor.

[Native evidence](2026-12-16-qwen35-q4-12260-context-split-q8-native.json)
· [8,212-token rung](2026-12-16-qwen35-q4-8212-context-split-q8.md)
· [Experiment tables](2026-12-16-experiment-tables-qwen35-q4-12260-context-split-q8-v1/index.md)
· [Ledger adoption](2026-12-16-qwen35-q4-12260-context-split-q8-adoption.json)
