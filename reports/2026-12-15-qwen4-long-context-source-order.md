# Qwen4 source order at 49K and 98K input tokens

Replacing a regional rule near the end of the packet left **224 tokens**
after the common prefix at both lengths. Replacing the same rule in the
original middle position left **24,653** and **49,256** tokens. These are
exact token counts. They give the most input a prefix cache could skip
and make no claim about which state a live server will restore.
[Machine-readable results](2026-12-15-qwen4-long-context-source-order.json)

| Configured slot | Regional source position | Input tokens | Common prefix after edit | Input left if the whole prefix is reused |
|---:|---|---:|---:|---:|
| 65,536 | Before `docs/policy/start.md` | 49,123 | 2,482 | 46,641 |
| 65,536 | Original middle | 49,123 | 24,470 | 24,653 |
| 65,536 | Before the closing source-bundle marker | 49,123 | 48,899 | 224 |
| 131,072 | Before `docs/policy/start.md` | 98,332 | 4,943 | 93,389 |
| 131,072 | Original middle | 98,332 | 49,076 | 49,256 |
| 131,072 | Before the closing source-bundle marker | 98,332 | 98,108 | 224 |

The test moved only the 149-byte `docs/policy/region.md` block. It kept
the rendered template, all other source bytes, the rest of the source
order, the 1,024-token reply reserve and the separate 128-token margin.
For each position, the cold and cache-enabled repeat have identical
tokens. The edit changes the same regional value in every layout. The
omitted-source control stays at 67 tokens. Equal suffixes are excluded
from the reuse counts because the preceding context changed.
[Original packet controls](2026-12-14-qwen4-occupied-64k-128k-packet-recheck.md)

The pinned native CPU tokenizer and Qwen4 template validated eight newly
rendered cold and edited packets. The original middle and omission cases
were checked against their saved native vectors. The fresh tokenizer runs
peaked at **123.21 MiB** working set and loaded zero weight tensors. There
were zero generation requests. The result leaves live cache reuse, KV
residency, latency, citations and edited-rule correctness open. In the
earlier 16K-slot checkpoint-off run, the server reused zero tokens even
with stable input. [12K position controls](2026-12-13-qwen4-12267-source-order-prefix.md)
· [Earlier weighted context results](2026-12-13-archived-context-ladder-cross-profile.md)

Use the existing Qwen4 12,267-token checkpoint pair and then the 24,570-token
32K control as the first live checks. Once those pass, compare the original
middle and late layouts with the same weights, checkpoint configuration and
single slot. Measure actual reused tokens, time to visible text, peak host
and GPU memory, the answer and source citation for the edited rule, and the
required missing-source reply. Keep the same precedence rules and grade the
changed answer before changing the IDE's source order. The live editor also
needs a test with its actual resolved instruction files.
