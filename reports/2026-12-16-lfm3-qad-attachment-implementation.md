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

The 2,048-token successor preserves the exact input, weight artifact,
sampler, 128-token reasoning limit and memory limits. It may need a
shorter collection window to run before the weighted observer's deadline.
