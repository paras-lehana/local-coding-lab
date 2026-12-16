# Qwen3.5 Q8 matches Q6 on the screenshot severity enum

A lowercase severity enum raised Qwen3.5-0.8B Q8_0 from **10/12 to
12/12** on the screenshot. Both Q6 and Q8 recovered the same two
diagnostics, copied the exact paths, and returned null for the redacted
build commit. With no image, both returned an empty diagnostic array
and null. Q8 decoded 882 image tokens in 56 batches and zero in the
omission control. The original completed streams and actual image bytes
were checked before scoring.

| Model and condition | Fields | Omission | Image / omission wall time |
|---|---:|---|---:|
| Q6 severity enum | 12/12 | Exact | 20.50 s / 1.37 s |
| Q8 typed without severity enum | 10/12 | Exact | Earlier matched control |
| Q8 severity enum | 12/12 | Exact | 23.58 s / 2.75 s |

The Q8 Windows CPU Job used the same 4K slot, Q8 KV and F16 projector.
The measured peak resident process used **1.191 GiB**. Available RAM
stayed above **3.822 GiB** and available commit above **6.614 GiB**.
Its owned Job exited empty with unchanged tracked Windows events.

The planned per-request deadline was 75 seconds. The media collector
actually serialized 600 seconds, under a **240-second native Job**.
Both requests completed within 75 seconds. The ledger keeps the planned
and effective settings separate. This pair establishes the same result
on this image. It does not show that Q8 decodes more facts than Q6.

[Exact Q8 trace](2026-12-16-qwen35-q8-4k-typed-severity-native.json)
? [Independent grade and Q6 comparison](2026-12-16-qwen35-q8-4k-typed-severity-audit.json)
? [Earlier Q8 without enum](2026-12-16-qwen35-q8-4k-typed-abstention.md)
? [Q6 severity enum](2026-12-16-qwen35-q6-4k-typed-severity.md)
