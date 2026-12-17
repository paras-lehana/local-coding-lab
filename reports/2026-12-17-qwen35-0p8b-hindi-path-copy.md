# Qwen3.5 0.8B exact Hindi filenames on the RTX 3080 workstation

The Q8_0 CPU profile copied `logs/आज.txt` exactly with and without a
verbatim-copy cue. It completed the two requests in **0.89 and 1.61
seconds**. Both replies contained six output tokens. The original
Sarvam message bodies matched byte for byte. [Native replies, render hashes and closure](2026-12-17-qwen35-0p8b-q8-hindi-path-copy-native.json)

| Setting | Original message | With the verbatim cue |
|---|---|---|
| Qwen3.5 0.8B Q8_0, native thinking off | 1/1 · 0.89 s | 1/1 · 1.61 s |
| Sarvam 30B community IQ2_M, thinking on with cap 32 | Translated the path | Translated the path and echoed the cue |
| Sarvam 30B official Q4_K_M, thinking on with cap 32 | Translated the path under the matched original message | Pending after the 4K coding guard stop |

Qwen's model-specific template, reasoning policy and context differ from
the Sarvam deployments. This result supports a small literal-copy
baseline. File discovery, long-history retrieval and executable coding
use separate fixtures. [Prior Sarvam cue pair](2026-12-12-sarvam30-compact-coding-and-hindi-verified.json) ·
[Official Sarvam Q4 result](2026-12-17-sarvam30-official-q4-literals.md)

The 2K Q8 CPU KV allocation was **12.75 MiB**. The native scope sampled
at least **3.16 GiB** available RAM and **9.12 GiB** available commit
with a 1 GiB working-set limit. The first admission attempt had zero
requests and a maximum of 3.96 GiB available physical RAM. The second
attempt launched after three qualifying samples and closed with unchanged
monitored events. Initial Q4_K_M and Q6_K admission attempts peaked at
4.13 and 4.06 GiB. Separate 40-sample watches peaked at 3.21 and 2.26 GiB,
below the shared 4.25 GiB entry floor. Both lower-precision files still owe
their native comparisons. [Closed admission watches](2026-12-17-qwen35-0p8b-hindi-quant-capacity-retry.json)

The installed Q4, Q6 and Q8 files match byte for byte on all eight encoded
tokenizer and chat-template fields. The native rendered requests and literal
answers for Q4 and Q6 remain pending. [Exact header comparison](2026-12-17-gguf-quant-tokenizer-header-invariants.md)
