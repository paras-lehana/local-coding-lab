# LFM3 1.7B Q4 inventory seed comparison at 512 output tokens

All five requests hit the **512-token output cap**. Each produced
visible text and a length termination. No reply reached the final
condition required for the code checks. Repeating seed 75 reproduced
the visible truncated reply byte for byte. These are five live
attempts and zero correctness grades.
[Exact stream, memory and closure evidence](2026-12-16-lfm3-q4-bounded-inventory-native.json)

| Request | First visible text | Wall time | Decode |
|---|---:|---:|---:|
| Greedy 73 | 1.80 s | 31.00 s | 17.50 tok/s |
| Sample 73 | 1.56 s | 30.87 s | 17.44 tok/s |
| Sample 74 | 1.51 s | 30.08 s | 17.88 tok/s |
| Sample 75 | 1.52 s | 31.30 s | 17.16 tok/s |
| Repeat 75 | 1.55 s | 32.15 s | 16.70 tok/s |

LFM3 received the same frozen inventory question as Qwen3.5, rendered
to 171 LFM3 tokens. It used CPU F16 K/V, one 2K slot, four threads,
32-token batch and microbatch. The request set `enable_thinking: false`
and the native template ended in `<think></think>`. Each visible reply
still began with a literal `<think>` and spent its 512-token budget
discussing the approach. The resident cap
and verified Job memory cap were 1.25 GiB. The process peaked at
**1.159 GiB resident** and **0.181 GiB private commit**. Available
physical RAM reached **3.508 GiB** and available commit **4.737 GiB**.
The Job closed and the full before and after event inventories matched.

The same question completed in all fifteen Qwen3.5 0.8B requests at
512 tokens. The compact Qwen3.5 Q4 lead on carried stock remains 8/18.
LFM3 uses its own tokenizer, cache and batch settings. Its next arm
raises greedy 73 and sampled 74 to 1,024 output tokens and allows up to
95 seconds per request. Both profiles keep the same memory guard.
[Qwen3.5 precision comparison](2026-12-16-qwen35-q8-bounded-inventory-native.md)
· [Table](2026-12-16-experiment-tables-lfm3-q4-bounded-inventory-v1/index.md) · [Ledger adoption](2026-12-16-lfm3-q4-bounded-inventory-adoption.json)
