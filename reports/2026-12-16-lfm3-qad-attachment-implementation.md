# LFM3 QAD on the four-source implementation task

The QAD Q4_0 artifact ran on the CPU-only **b13016** build with a 4,096-token
slot, f16 keys and values in system RAM, one slot, and a 1.25 GiB process
and Job limit. It received the same four source texts, rendered prompt
and **499 native input tokens** as stock LFM3 Q6. Seed 73, temperature 0,
top-k 20, top-p 0.95 and min-p 0 matched the request. The server activated
the 128-token reasoning budget and logged its forced end sequence.

| Condition | Observed result | Behavior |
|---|---|---|
| Stock LFM3 Q4, 1,024 output tokens | Output cap, incomplete Python | Ungraded |
| Stock LFM3 Q6, 1.25 or 1.50 GiB resident cap | Both stopped at the host RAM floor | Ungraded |
| LFM3 QAD Q4_0, 1,024 output tokens | First visible code at 21.53 s, length finish at 105.17 s | Ungraded |

QAD generated 1,024 tokens. The streamed code cut off within
`merge_config`. The isolated checks require a complete candidate. QAD's
1.133 GiB peak model working set and 0.204 GiB peak process private
allocation were observed with at least 3.763 GiB physical memory and
6.891 GiB commit headroom available to Windows. The owned Job emptied and
tracked Windows events matched before and after. The separate inventory
benchmark has three actual QAD grades. It does not substitute for this
implementation.
[Exact QAD request and stream evidence](2026-12-16-lfm3-qad-attachment-implementation.json)
? [Q6 placement controls](2026-12-16-lfm3-q6-attachment-implementation-ws15.json)
? [Inventory grades](2026-12-16-lfm3-qad-inventory-matched-seeds-native.md)

## What the extra output budget bought

| QAD output cap | First visible code | Last stream event | Whole reply | Closed code |
|---|---:|---:|---|---|
| 1,024 | 21.53 s | 105.17 s | Reached cap inside code | No closed block |
| 2,048 | 21.68 s | 202.61 s | Reached cap after trailing prose | 6/6 isolated behavior groups |

The longer request changed only `max_tokens`. It reproduced all **4,201**
visible characters from the shorter stream and ended with **8,859**.
There was exactly one closed Python block. The unchanged block passed
mutable isolation, dictionary/scalar conflicts, false and empty values,
bad roots, preservation of nested and unknown keys, and repeated-call
checks. The authored control passed 6/6 and the original buggy file
passed 0/6. The full reply still broke the source-only contract and had
a length finish. The lab therefore records six diagnostic passes for the
block and no whole-reply score.
[Longer exact native request](2026-12-16-lfm3-qad-attachment-implementation-output2048.json)
? [Isolated block and controls](2026-12-16-lfm3-qad-capped-attachment-draft-wasi.json)

The broad observer had no time for the 1,800-second Job under weighted
priority. The admitted retry used a **480-second Job** and a **360-second
request deadline** with the same memory floors. It used all 2,048
output tokens in 202.61 seconds, within that deadline. The result supports testing a structured source field or a stopping
rule as a separate request. More tokens gave the model enough room to
write the correct function and also allowed extra discussion.
[Serial admission proof](2026-12-16-lfm3-qad-output2048-serial-admission.json)
