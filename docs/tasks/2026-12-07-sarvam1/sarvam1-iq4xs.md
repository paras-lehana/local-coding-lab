# Sarvam-1 IQ4_XS · RTX 3080 base completion report

**16 December. Verify the exact Hindi path in the processed input.** The
middle edit changed one native token. The output used a different
filename spelling despite all four caches evaluating that changed
token. Both short examples used a different demonstration path from
their target and reproduced the target exactly. A same-wording
comparison is due at short and occupied lengths.
[Twenty-four archived request and reply checks](../../../reports/2026-12-16-sarvam1-raw-path-audit.md)

The pinned **1,384,249,184-byte** IQ4_XS file produced native continuations on the RTX 3080. Sarvam-1 contributes a compact Indic-language base model to the lab. Its short Hindi and English city examples passed, and both exact Unicode-path examples failed consistently. It is suitable for further Indic tokenizer and raw completion checks. The publisher describes it as a base completion model, so these trials occupy a separate cohort from the instruction and tool workflow. [Publisher card](https://huggingface.co/sarvamai/sarvam-1) · [Selection plan and alternate quants](../../model-research/2026-12-07/sarvam-1-device-control.md) · [Measured outputs and launch evidence](../../../reports/2026-12-07-sarvam1-iq4xs-gpu29-base-completions.json)

| Original prefix | Visible continuation, trimmed | Input tokens excluding special tokens | Local result |
|---|---|---:|---|
| Hindi Karnataka capital | `बैंगलोर` | 5 | Correct common Hindi name |
| English Karnataka capital | `Bangalore.` | 9 | Correct common English name |
| Hindi prefix containing `logs/आज.txt` | `../../logs/today.txt.` | 16 | Changed both the path and the filename |
| English prefix containing `logs/आज.txt` | `[/INST]` | 15 | Emitted a delimiter instead of the literal path |

The 2K native calls took **0.063–0.109 s** after readiness. Each added one special token to the measured tokenizer count, and each stopped at a requested line separator. Outputs ranged from two to twelve generated tokens. The city comparison measures two specific prefixes. A larger token-efficiency or Indic-quality suite remains open.

## What context capacity cost

With the same file, CUDA29 placement, GPU f16 K/V, one slot, sampler and short requests, the configured slot was the only argument changed. The same four final answers appeared byte for byte in all three arms, including both wrong path answers.

| Slot | Actual input range | Allocated CUDA f16 KV | Available RAM minimum | Free VRAM minimum | Peak process private commit |
|---:|---:|---:|---:|---:|---:|
| 2,048 | 6–17 | 224 MiB | 13.44 GiB | 4,443 MiB | 2.12 GiB |
| 4,096 | 6–17 | 448 MiB | 13.62 GiB | 4,182 MiB | 2.34 GiB |
| 8,192 | 6–17 | 896 MiB | 13.53 GiB | 3,736 MiB | 2.78 GiB |

CUDA model weights stayed at **1,247.49 MiB** and CPU mapped weights at **70.66 MiB**. The native log reported 29/29 GPU-layer slots, including output. The 28-block Llama-style header has eight KV heads. All three Jobs exited cleanly with unchanged checked Windows events. These three runs measured startup allocation with the same short input.

## Actual 7,642-token input, GPU and RAM KV

Each arm used the same IQ4_XS file, one 8K slot and 29 GPU layers. The only native changes were cache placement and precision. Native tokenization counted **7,642 tokens** for cold, repeat and middle edit. The exact repeat reused **7,641**, and the edited input reused **3,825**. The omitted-source request occupied 12 tokens and reused zero. [Matched requests, native buffers and original finals](../../../reports/2026-12-07-sarvam1-iq4xs-occupied-cache-and-demos.json)

| KV placement and type | Allocated KV | Cold wall | Exact repeat wall | Middle-edit wall |
|---|---:|---:|---:|---:|
| CUDA f16 | 896 MiB | 2.594 s | 0.125 s | 1.641 s |
| CUDA q8_0 | 476 MiB | 2.468 s | 0.125 s | 1.375 s |
| CPU f16 | 896 MiB | 26.188 s | 2.046 s | 18.671 s |
| CPU q8_0 | 476 MiB | 14.531 s | 0.844 s | 10.703 s |

Changing from f16 to q8_0 reduced the arena by **420 MiB**, about **47%**. Running the q8_0 cache in system RAM freed the cache's device allocation and increased cold wall time by about 12 s against CUDA q8_0. This shows the placement and latency tradeoff on one dense model. The 896 MiB CUDA f16 arena was present both for the tiny inputs and for the 7,642-token workload in the same 8K slot. Occupied token counts rose within that reservation. This experiment did not measure physical page residency.

Every cache arm returned `logs/today.txt` for the original `logs/आज.txt` and `logs/kal.txt` for the edited `logs/कल.txt`. Cache reuse was correct at the token level while exact retrieval failed. In a separate short condition with one worked example per language, the model reproduced `logs/आज.txt` both times. Use a separate quality check for long inputs with near-duplicate paths.

## Two raw Python continuations

Both original one-line completions parsed once joined to their exact supplied prefixes. In the isolated checks, the port implementation returned 8080 from an empty dict, ignored a supplied default and raised `AttributeError` for three nonempty dictionary cases because it used `config.port`. The path implementation returned integer zero instead of the required Unicode string. The two completions passed **1/6** behavior checks. These are raw completion cases, with no chat-agent score. [Source-pinned isolated results](../../../reports/2026-12-07-sarvam1-iq4xs-occupied-cache-and-demos.json)

## Configuration and reproduction

The weight came from [bartowski's Sarvam-1 GGUF conversion](https://huggingface.co/bartowski/sarvam-1-GGUF), revision `3bcf10bf1d019a55a8824cb648eb1b990a05ed41`. SHA256 `1d630290e6ea3b82de0812a0a5b8f3e05a7d5c8b418f5d5d7de60c1dffb6771e` was checked on disk. Sarvam labels the original model noncommercial. The evidence used the pinned [Prism b12303 CUDA runtime](https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12303-ba8becb), no speculative draft, no projector, mmap and no repack/warmup. Batch and microbatch were 32 with six CPU and six batch threads.

Under a fresh owned launch, set `--ctx-size 2048`, `4096` or `8192` with `--gpu-layers 29 --parallel 1 --kv-offload --cache-type-k f16 --cache-type-v f16`. Use the local raw `/completion` endpoint with the report's exact text, `n_predict=24`, temperature 0, seed 73, cache reuse disabled and CR/LF stops. The long-input pair enables reuse for the repeat and middle edit. Its CPU arms use `--no-kv-offload` and its q8_0 arms use that type for both K and V.

| Reporting area | Disposition |
|---|---|
| Identity and source | **Done for IQ4_XS.** Complete file verified. One observed trained identity across all three context settings. |
| Short requests | **Done for base completion.** Four original finals in each of three owned clean runs. A chat greeting is outside this cohort. |
| Instructions and actual files | **Unsupported for the tested base workflow.** It receives raw text with no file tools. Exact Unicode path continuation failed in both languages. |
| Executable code | **Done for the two base-completion checks.** Valid syntax and 1/6 isolated behavior checks. Chat-oriented coding and tool scores do not apply here. |
| Context and memory | **Partial.** Configured f16 allocation at 2K/4K/8K. Four matched 7,642-token GPU/RAM f16/q8 configurations measured. Exact long-path recall failed. Physical page growth was unmeasured. |
| Precision and useful tuning | **Partial.** Only IQ4_XS weights loaded. f16 and q8_0 caches measured at both placements. The pinned Q6 file needs additional disk space. |
| Advertised strengths | **Partial.** Hindi city name and exact-path checks run. Broader Indic script coverage and token density remain open. Text-only model. |
| Normal VS Code | **Unsupported for the tested base workflow.** No instruction-agent or editing adapter claimed. |
| Decision and reproduction | **Exact weight retired after test and report.** The pinned source can reproduce the base-completion controls. Remaining Indic and higher-precision cases are queued. [Storage receipt](../../../reports/2026-12-07-param1-q6-sarvam-iq4xs-olmo-storage-rotation.json) |
