# Retired weights and reproducible restores

16 December 2026. Matched 15 exact roster files to earlier retirement receipts.
Fourteen exact weights were retired. For Qwen3.5 9B Q4, only the physical E: duplicate
was retired. Its existing C: staging copy is still reachable through the junction.
This review removed no files and sent no model requests.

## Verified routes

Each successful pinned URL returned the first 4,096 bytes of the GGUF with
HTTP 206. The full object length and the publisher-linked SHA-256 matched the
recorded artifact. The evidence includes the prefix digest and the earlier
receipt digest. A future full download must still verify its own SHA-256.

| Roster | Exact file | GiB | Recorded disposition | Restore |
|---|---|---:|---|---|
| M02 | `flint-UD-Q3_K_XL.gguf` | 17.225 | Exact weight retired | [Historical revision](https://huggingface.co/unsloth/flint-GGUF/resolve/20468edfc38ab43d6914cc88b08cbecb05d0fc62/flint-UD-Q3_K_XL.gguf) |
| M03 | `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` | 20.614 | Exact weight retired | [Historical revision](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/resolve/a483e9e6cbd595906af30beda3187c2663a1118c/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf) |
| M04 | `gemma-4-26B_q4_0-it.gguf` | 13.448 | Exact weight retired | [Historical revision](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/resolve/d1c082be9cf3c8a514acf63b8761f4b41935842e/gemma-4-26B_q4_0-it.gguf) |
| M06 | `gemma-4-31B_q4_0-it.gguf` | 16.439 | Exact weight retired | [Historical revision](https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf/resolve/59dde24573e7e61570dba08b18a2e1fe246955ed/gemma-4-31B_q4_0-it.gguf) |
| M09 | `Qwen3-Coder-Next-Q4_K_M.gguf` | 45.196 | Exact weight retired | [Historical revision](https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF/resolve/ce09c67b53bc8739eef83fe67b2f5d293c270632/Qwen3-Coder-Next-Q4_K_M.gguf) |
| M10 | `LFM2.5-24B-A2B-QAD-Q4_0.gguf` | 12.646 | Exact weight retired | [Replacement revision](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF/resolve/d790f111166905bfb36a81e12a403701ac23a1ca/LFM2.5-24B-A2B-QAD-Q4_0.gguf) |
| M13 | `gemma-4-12b-it-qat-q4_0.gguf` | 6.497 | Exact weight retired | [Historical revision](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/resolve/29d097773436b69ff9feafd636ab4cf873786537/gemma-4-12b-it-qat-q4_0.gguf) |
| M16 | `Dhir-5B-A1.7B-Q4_K_M.gguf` | 3.131 | Exact weight retired | [Historical revision](https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-GGUF/resolve/b5381fa9c861244b0295dbbfe6b444a430626ede/Dhir-5B-A1.7B-Q4_K_M.gguf) |
| M17 | `Qwen3.5-9B-Q4_K_M.gguf` | 5.290 | E: duplicate retired, C: copy remains | [Historical revision](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q4_K_M.gguf) |
| M23 | `sarvam-1-IQ4_XS.gguf` | 1.289 | Exact weight retired | [Historical revision](https://huggingface.co/bartowski/sarvam-1-GGUF/resolve/3bcf10bf1d019a55a8824cb648eb1b990a05ed41/sarvam-1-IQ4_XS.gguf) |
| M29 | `Qwen3.5-4B-Q6_K.gguf` | 3.284 | Exact weight retired | [Historical revision](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/resolve/e87f176479d0855a907a41277aca2f8ee7a09523/Qwen3.5-4B-Q6_K.gguf) |
| M36 | `qwen2.5-coder-14b-instruct-q4_k_m.gguf` | 8.371 | Exact weight retired | [Historical revision](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-GGUF/resolve/d0a692ef765eefbf2fabb130b3cb2e8917e3d225/qwen2.5-coder-14b-instruct-q4_k_m.gguf) |
| M41 | `DeepSeek-R1-Distill-Qwen-14B-Q4_K_M.gguf` | 8.371 | Exact weight retired | [Historical revision](https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF/resolve/7b05b58b41f623e66fc74cd27b35475267b2f3e3/DeepSeek-R1-Distill-Qwen-14B-Q4_K_M.gguf) |
| M42 | `DeepSeek-R1-Distill-Qwen-32B-IQ2_XXS.gguf` | 8.408 | Exact weight retired | [Historical revision](https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF/resolve/1dc8cf9ffa5dd333057ea1b09ccf4772d8726dec/DeepSeek-R1-Distill-Qwen-32B-IQ2_XXS.gguf) |
| M49 | `gemma-3-12b-it-qat-int4-Q4_0.gguf` | 7.520 | Exact weight retired | [Historical revision](https://huggingface.co/unsloth/gemma-3-12b-it-qat-int4-GGUF/resolve/51e127482ba2d204ff4eaad5ec1a95f852d8f5d4/gemma-3-12b-it-qat-int4-Q4_0.gguf) |

The old LiquidAI LFM2.5 24B QAD revision returns 404. Revision
`d790f111166905bfb36a81e12a403701ac23a1ca` serves the same
13,578,190,880-byte object with SHA-256
`d1c03f73ecaf61017d70419eec9e5dc0b05d50ae26c23d522829b934fbabf8a5`.
The download catalog now uses the verified revision for QAD Q4_0.
The roster retains the historical revision for its earlier run.
The separate Q8_0 candidate had the same 404. A follow-up range read on
the replacement revision matched its recorded 25,493,732,640 bytes and
publisher SHA-256. Its download catalog now also uses the working pin.
Q8_0 remains an untried candidate outside the 15 retirement entries.
[Publisher QAD Q4_0](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF/blob/d790f111166905bfb36a81e12a403701ac23a1ca/LFM2.5-24B-A2B-QAD-Q4_0.gguf)
? [Publisher Q8_0](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF/blob/d790f111166905bfb36a81e12a403701ac23a1ca/LFM2.5-24B-A2B-Q8_0.gguf)

## Current disk and benchmark status

E: had **12.986 GiB free**. The 12.5 GiB reserve leaves **0.486 GiB**
for transfers. Restoring the smallest reviewed retired weight, Sarvam-1
IQ4_XS, requires **0.803 GiB more** before transfer scratch space.
Use complete target-set bytes and the current free-space check when
scheduling a restore. The C: junction consumes no duplicate model bytes on E:.

The review closes 15 pending storage entries. The outstanding native,
saved-editor, precision, context and held-out cases remain in the model
checklists. The live serial queue carries Qwen4, LFM3 and four compact
Qwen3.5 arms against their existing RAM and commit floors.

At 01:28 IST the observer had collected 845 samples and dispatched none.
Peak available physical RAM was 4.66 GiB and peak available commit was
6.70 GiB. The latest sample showed 3.16 GiB RAM and 4.48 GiB commit.
A process check found the observer at about 30 MiB resident with no
inference child. Ollama reported no loaded models. The check found no
idle lab model process to close for RAM.
[Serial queue and admission contract](2026-12-15-qwen35-event-answer-budget-followup.md)

[Exact receipts and HTTP evidence](2026-12-16-storage-retirement-restore-reconciliation.json)
? [Current model roster](../catalog/candidate-roster-50.json)
? [Experiment cursor](../docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)
