# Sarvam-1 IQ4_XS · RTX 3080 base completion report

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

CUDA model weights stayed at **1,247.49 MiB** and CPU mapped weights at **70.66 MiB**. The native log reported 29/29 GPU-layer slots, including output. The 28-block Llama-style header has eight KV heads. All three Jobs exited cleanly with unchanged checked Windows events. These runs measured startup allocation and short requests in the configured slots. Long-input retrieval and the physical residence of individual cache pages are unmeasured.

## Configuration and reproduction

The weight came from [bartowski's Sarvam-1 GGUF conversion](https://huggingface.co/bartowski/sarvam-1-GGUF), revision `3bcf10bf1d019a55a8824cb648eb1b990a05ed41`. SHA256 `1d630290e6ea3b82de0812a0a5b8f3e05a7d5c8b418f5d5d7de60c1dffb6771e` was checked on disk. Sarvam labels the original model noncommercial. The evidence used the pinned [Prism b12303 CUDA runtime](https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12303-ba8becb), no speculative draft, no projector, mmap and no repack/warmup. Batch and microbatch were 32 with six CPU and six batch threads.

Under a fresh owned launch, set `--ctx-size 2048`, `4096` or `8192` with `--gpu-layers 29 --parallel 1 --kv-offload --cache-type-k f16 --cache-type-v f16`. Use the local raw `/completion` endpoint with the report's exact text, `n_predict=24`, temperature 0, seed 73, cache reuse disabled and CR/LF stops. The native report contains the measured conditions and request hashes. A calibrated 8K slot has been observed. Its first long-input trial remains open.

| Reporting area | Disposition |
|---|---|
| Identity and source | **Done for IQ4_XS.** Complete file verified. One observed trained identity across all three context settings. |
| Short requests | **Done for base completion.** Four original finals in each of three owned clean runs. A chat greeting is outside this cohort. |
| Instructions and actual files | **Unsupported for the tested base workflow.** It receives raw text with no file tools. Exact Unicode path continuation failed in both languages. |
| Executable code | **Not tried.** A separately specified raw code-prefix test can be graded. Chat-oriented coding and tool scores do not apply here. |
| Context and memory | **Partial.** Measured configured f16 allocation at 2K/4K/8K with identical short payloads. Actual long inputs, prefix reuse and CPU/q8 placement are open. |
| Precision and useful tuning | **Partial.** Only IQ4_XS loaded. The pinned Q6 file needs additional disk space. Other formats still need matched tests. |
| Advertised strengths | **Partial.** Hindi city name and exact-path checks run. Broader Indic script coverage and token density remain open. Text-only model. |
| Normal VS Code | **Unsupported for the tested base workflow.** No instruction-agent or editing adapter claimed. |
| Decision and reproduction | **Retain pending controlled follow-up and storage review.** Keep it separate from coding-agent rankings and production settings. |
