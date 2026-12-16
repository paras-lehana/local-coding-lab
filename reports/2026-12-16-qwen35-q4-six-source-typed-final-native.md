# Qwen3.5 0.8B Q4 and LFM3 QAD on the same six-file history

Qwen3.5 Q4 produced valid JSON in **38.54 seconds** with **3/9
correct facts and 0/8 grounded citations**. LFM3 QAD produced valid
JSON in **76.41 seconds** with **2/9 facts and 1/8 grounded citations**.
Both used the same historical source bodies and typed JSON shape.
Neither passed the strict answer contract. This benchmark measures
the use of supplied file results and records zero new reads.
[Exact Qwen3.5 native evidence](2026-12-16-qwen35-q4-six-source-typed-final-native.json)
· [LFM3 QAD result](2026-12-16-lfm3-qad-six-source-typed-final-native.md)

| Model | Rendered input | First visible | Finished in | Peak resident | Facts | Grounded citations |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5 0.8B Q4 | 2,750 tokens | 22.99 s | 38.54 s | 0.687 GiB | 3/9 | 0/8 |
| LFM3 1.7B QAD | 2,440 tokens | 56.60 s | 76.41 s | 1.149 GiB | 2/9 | 1/8 |

Qwen3.5 got the service, deletion rule and absent API key right.
It returned default endpoint and timeout values and missed the
zero-retry and disabled local override. It omitted `AGENTS.md`
from the inventory and put answer values where source paths
belonged. The shared schema constrained those citation fields to
strings. Exact path correctness remained part of the grade.

Both configurations ran on CPU, used one 4K slot, F16 K/V, and a
verified 256-token reasoning budget. Each native render preserved the
six archived tool-result strings. The render token count differs by
checkpoint. The owned Jobs closed with matching Windows event records
and fresh weighted-observer samples. Qwen3.5's next arm changes the
serialization of three tool-result strings to literal Unicode and
checks that their decoded data is identical. The analogous QAD
arm previously deferred before native review on memory.
[Table](2026-12-16-experiment-tables-qwen35-q4-six-source-typed-final-v1/index.md) · [Adoption](2026-12-16-qwen35-q4-six-source-typed-final-adoption.json)
