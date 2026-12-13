# Qwen3.5-0.8B precision and output-cap calibration

The installed **Q4_K_M, Q6_K and Q8_0** GGUF files share eight byte-identical
tokenizer metadata fields, including the vocabulary, merges and chat
template. Verified all **36** queued coding payloads against the twelve
archived Q8 inputs, allowing only the endpoint model alias to differ. The
reused tokenizer reproduced all **1,029 token IDs** and native-rendered
bytes from an independent archived context request.
[Metadata, request pins and token vectors](2026-12-13-compact-coding-input-and-output-cap-calibration.json)

| Check | Measured result |
|---|---|
| Queued thinking-off coding inputs | 96?242 tokens. All twelve counts match the earlier native Q8 full-suite replies. |
| Thinking-on framing control | Each input is two tokens shorter than the corresponding off prompt. |
| 16K slot headroom after the original 2,048-token reply allowance | At least 14,094 tokens across all twelve prompts. |
| Original Q8 cases stopped at 2,048 generated tokens | CSV streaming, two-file invoice and JavaScript deep merge. |
| Larger-cap control | Nine pinned requests across three tasks and quants. Each has identical rendered bytes and token IDs to its 2,048-cap counterpart. |

The earlier Q8 coding run had a measured **16,384-token slot**. The three
cutoffs therefore reached the reply limit while the slot still had room.
Use the same current CPU runtime and run the fixed 2,048 output comparison
first. Match each quant with its own **4,096 output** control on the three
tasks. Keep the slot, seed, thinking mode and 1,200-second case deadline
fixed and grade a longer reply only if it completes. The unchanged
historical context request calibrated the tokenizer byte-for-byte. The
older coding suite records input counts, so it supplies count evidence
for those twelve replies. The current native jobs still need to verify
their rendered prompts and IDs.
[Original Q8 suite](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json)
? [First native pair](2026-12-13-qwen35-0p8b-matched-frozen-coding-queue.md)

The calibration used installed files and the pinned CPU rendering library
while available RAM was approximately **2.4 GiB**. It did not load weights
or send generation requests. Native admission remains at **6 GiB** for the
next coding run.
