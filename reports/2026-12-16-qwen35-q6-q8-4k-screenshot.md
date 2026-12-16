# Qwen3.5 Q6 and Q8 screenshot controls on CPU

Both quants received the exact screenshot and completed an answer.
Each copied **10/12 diagnostic fields** into a fenced JSON array.
Both kept uppercase severities and omitted the required top-level
object and build-commit field. The original formatting contract
failed in both cases. The inner-array check preserves the model's
original field values and measures what it did extract.

| Weight quant | Screenshot | Omitted-image control |
|---|---|---|
| Q6_K | 882 image tokens. Natural stop in 19.08 s. 10/12 fields inside the fence. | Zero image tokens. Invented diagnostics and reached 1,024 output tokens in 42.21 s. |
| Q8_0 | 882 image tokens. Natural stop in 22.01 s. 10/12 fields inside the fence. | Zero image tokens. Invented two diagnostics and omitted the build-commit field in an 8.19 s final. |

The launcher changed only the quantized weights and deployment alias.
Both runs used the same CPU F16 projector, a single 4K slot, Q8 K/V,
and a 1.5 GiB process and Job cap. They decoded the same 56 successful
batches per image. Native input was 958 tokens with the image and 74
without it. Each transcript and terminal event was checked against the
original request, response and fixture. Both Jobs closed empty with
unchanged monitored Windows events.
[Q6 native evidence](2026-12-16-qwen35-q6-4k-screenshot-native.json)
[Q8 native evidence](2026-12-16-qwen35-q8-4k-screenshot-native.json)
[Independent media, stream and field checks](2026-12-16-qwen35-q6-q8-4k-screenshot-audit.json)

The next comparison adds a response schema to the Q6 requests while
holding the prompt and image bytes fixed. The schema checks the
top-level object, field types and null support. Check missing-image
abstention and recognized values independently of valid JSON delivery.
[Ledger adoption](2026-12-16-qwen35-q6-q8-4k-screenshot-adoption.json)
[All configurations](2026-12-16-experiment-tables-qwen35-q6-q8-4k-screenshot-v1/index.md)
