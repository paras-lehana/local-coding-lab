# Qwen3.5 0.8B — matched 2K CPU Python coding trial

The experiment changes only the GGUF precision. Each requested arm
uses the same CPU-only b13016 build, one 2,048-token slot, CPU q8_0
K/V, 4 threads, 16-token batch and microbatch, native Flash Attention,
mmap and a 1 GiB working-set cap. Thinking is off. The registered
request uses 352 input tokens, up to 1,024 output tokens and a
90-second request deadline. The exact native render must match before
the request is sent. The fixture requires a complete standalone Python
implementation with validation and signed per-account reconciliation.

## Closed runs

| Weights | Whole request | First visible text | Decode | Peak working set / process private memory | Result |
|---|---:|---:|---:|---:|---|
| Q6_K | 50.09 s | 2.53 s | 21.51 tok/s | 0.738 / 0.367 GiB | Output cap at 1,024 tokens. Unclosed fence. |
| Q4_K_M | 63.81 s | 2.22 s | 16.61 tok/s | 0.639 / 0.367 GiB | Output cap at 1,024 tokens. Stops inside a string literal. |
| Q8_0 | No terminal reply | Partial stream only | Unavailable | 0.898 / 0.367 GiB | RAM guard at 2.972 GiB. The last stream event arrived at 21.56 s, with 1,041 visible characters preserved across the partial reply. |

The Q6 fragment repeats whole grouping code and rejects negative cents
before reconciliation. The Q4 fragment spends its output on validation
helpers and leaves the main reconciliation unfinished. These are
observations on the raw fragments. All three executable behavior scores
are unset because the answers are incomplete. The process timings show one
apps-open sample per arm. The faster Q6 sample needs repeats with matched
host pressure before it supports a throughput decision.

## What made the comparison possible

The serial queue allowed Qwen4 and LFM3 first priority. It selected the
compact trials only when the narrower CPU profile admitted. At actual
launch the compact profile required at least 4.25 GiB available physical
RAM and 6.75 GiB available commit. The live stops remain 3 GiB RAM and
6 GiB commit. All three recorded Jobs closed with their ownership proof
and the same Windows event inventory before and after. Desktop
applications stayed open during the comparison.

Separately, all three installed weights were hashed in full with a 4 MiB
unbuffered read and a sector tail. Each matched its recorded publisher
SHA-256. Their exact CPU-only arguments, source pins and 25 historical
stopping records were reviewed without loading a model. The live observer
performed its own fresh launch reviews for these requests. The staged
reviews demonstrate a low-memory preparation path, with zero inference
requests credited to that preparation.

[Exact native evidence](2026-12-15-qwen35-2k-matched-event-native.json)
· [Frozen fixture](../benchmarks/fixtures/event-reconciliation-v1/prompt.md)
· [Admission and native token planning](2026-12-15-weighted-and-qwen35-2k-admission-closeouts.md)
