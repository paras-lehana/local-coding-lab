# Qwen3.5 0.8B exact Hindi filenames on the RTX 3080 workstation

The Q8_0 CPU profile copied `logs/आज.txt` exactly with and without a
verbatim-copy cue. It completed the two requests in **0.89 and 1.61
seconds**. Both replies contained six output tokens. The original
Sarvam message bodies matched byte for byte. [Native replies, render hashes and closure](2026-12-17-qwen35-0p8b-q8-hindi-path-copy-native.json)

| Setting | Original message | With the verbatim cue |
|---|---|---|
| Qwen3.5 0.8B Q4_K_M, native thinking off | 1/1 · 0.53 s | 1/1 · 0.92 s |
| Qwen3.5 0.8B Q6_K, native thinking off | 1/1 · 0.64 s | 1/1 · 1.14 s |
| Qwen3.5 0.8B Q8_0, native thinking off | 1/1 · 0.89 s | 1/1 · 1.61 s |
| Sarvam 30B community IQ2_M, thinking on with cap 32 | Translated the path | Translated the path and echoed the cue |
| [Sarvam 30B official Q4_K_M](2026-12-17-sarvam30-official-q4-code-ws125.md), thinking on with cap 32 | Translated the path in 81.27 s | Translated the path and echoed the cue in 126.58 s |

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
below the shared 4.25 GiB entry floor. [Closed admission watches](2026-12-17-qwen35-0p8b-hindi-quant-capacity-retry.json)

The installed Q4, Q6 and Q8 files match byte for byte on all eight encoded
tokenizer and chat-template fields. [Exact header comparison](2026-12-17-gguf-quant-tokenizer-header-invariants.md)

## Matched Q4 and Q6 reruns

Both weights passed both requests after capacity recovered. The rendered
prompt hashes match Q8 for each case. Only the alias changes in the API
payload. The process command changes the model file and alias. All three
use a 2,048-token CPU slot, 12.75 MiB Q8 KV, batch and microbatch 16,
four threads, thinking off, seed 73, temperature zero and a 192-token
output allowance. Each control processed 47 input tokens and each cued
request processed 73. All six finished normally after six generated
tokens with no cached prompt tokens. Each Job closed with unchanged events.

| Weight | GGUF bytes | Peak sampled working set | Peak sampled private commit | Minimum free RAM |
|---|---:|---:|---:|---:|
| Q4_K_M | 532,517,120 | 653.5 MiB | 374.6 MiB | 5.93 GiB |
| Q6_K | 639,029,504 | 756.3 MiB | 372.8 MiB | 5.46 GiB |
| Q8_0 | 811,843,840 | 918.9 MiB | 374.5 MiB | 3.16 GiB |

The observed Q4 copies took the least time. Each prompt ran once per
weight, under different desktop pressure. This is a tie on literal
accuracy. It gives no reason to spend more RAM for this specific copy
task. The original archive comparison remains frozen.
[Verified wire and memory data](2026-12-17-qwen35-0p8b-hindi-q4-q6-native.json) ·
[Four new ledger rows](2026-12-17-qwen35-0p8b-hindi-q4-q6-adoption.json)

### How the trial obtained RAM

Windows released resident pages from one idle Edge renderer, then eight
other background renderers. The first pass required zero I/O and left
3.40 GiB available after six seconds. The second allowed at most 64 KiB
I/O and 64 page faults in ten seconds, with at most 0.032 CPU seconds.
All nine retained the same process identities during their respective
checks. No application was terminated. During the second pass, available
physical memory moved from 3.31 to 3.78 GiB immediately and to 4.92 GiB
after six seconds. The trial still had to clear the original native gates.
Desktop activity can also move these numbers. The pages may fault back
in later, and a working-set release does not cancel private allocations.
