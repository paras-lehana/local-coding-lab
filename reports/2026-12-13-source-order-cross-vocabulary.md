# Source placement and thinking mode on Bolt E4B and LFM3

Putting the changing file last increased the matching token prefix on
both compact models. The same thinking toggle preserved nearly the full
prefix on LFM3 and changed Bolt's prompt at its beginning.
[Exact token vectors and source hashes](2026-12-13-source-order-cross-vocabulary.json)

The test reused the same three synthetic source files and the original
question from Qwen4's 12K source-position experiment. The renderer kept
the exact source text. Only the location of the regional file and the
explicit thinking setting varied. The two compact templates reproduced
their prior native short-control renders and token counts before the
long inputs were measured.
[Qwen4 fixture and original evidence](2026-12-13-qwen4-12267-source-order-prefix.md)

| Tokenizer and setting | Total edited input | Matching prefix, early source | Matching prefix, middle source | Matching prefix, late source | Minimum fresh tokens, late source |
|---|---:|---:|---:|---:|---:|
| Qwen4 35B, high, earlier control | 12,267 | 640 | 6,043 | 12,043 | 224 |
| LFM3 1.7B Q4, thinking off | 12,799 | 654 | 6,301 | 12,572 | 227 |
| LFM3 1.7B Q4, thinking on | 12,798 | 654 | 6,301 | 12,572 | 226 |
| Bolt E4B Q4, thinking off | 11,174 | 575 | 5,493 | 10,952 | 222 |
| Bolt E4B Q4, thinking on | 11,181 | 582 | 5,500 | 10,959 | 222 |

The final column assumes perfect reuse of the matching prefix. A
runtime may process more tokens depending on checkpoint and KV state.
All compared renders leave space for a 1,024-token reply in a
16,384-token slot by tokenizer count.

| Same cold source bundle, thinking switch | Off input | On input | Shared leading tokens |
|---|---:|---:|---:|
| LFM3 1.7B Q4 | 12,800 | 12,799 | 12,799 |
| Bolt E4B Q4 | 11,174 | 11,181 | 2 |

LFM3 changes the assistant's starting marker at the end. Bolt inserts
a system turn near the start. Warm independent on and off Bolt
sessions before comparing performance. Retain the same-layout,
same-mode middle and late arms first, then change the mode on an
identical packet as a separate test. Score changed-rule fidelity,
all six source mappings, the missing value and exact omission answer
alongside measured reuse and prefill.

The probe checked 36 serialized renders and 28 distinct long and
omission vectors, plus two short native-control vectors. Its biggest
vocabulary-only process peaked at **174.96 MiB working set**.
Live cache reuse, prefill and answer quality remain pending.
