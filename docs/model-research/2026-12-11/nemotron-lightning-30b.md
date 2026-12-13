# NVIDIA Nemotron 3.5 Lightning 30B-A3B

**13 December · native vocabulary and template verified.** Exact
Lightning metadata accepted by b13016. Both thinking settings carry
all six frozen files in 1,887 input tokens. Low, medium, high and
xhigh rendered identical prompts. Hindi input preserved its exact
path. The full weight transfer and native generation remain pending.
[Tokenizer qualification and 4K test order](../../../reports/2026-12-13-nemotron-lightning-native-vocabulary.md)

**11 December source review.** The December hardware guide lists Lightning as a larger agent option. NVIDIA positions it as a hybrid Mamba/attention MoE for long-running tool use. This is a separate checkpoint from Bolt E4B and Bolt 74B. The verified portable first option is the **18.90 GB** official Q4_0 text file. Bartowski's IQ2_XXS saves only **60 MB** versus that file, so start with the official Q4_0. Its standard-reserve transfer needs **30.10 GiB free** before staging scratch. Full transfer and native load are pending. [NVIDIA model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) · [GGML tree](https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF/tree/main) · [Bartowski file comparison](https://huggingface.co/bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF) · [Exact artifact and bounded header](../../../reports/2026-12-11-nemotron-lightning-q4-artifact-preflight.json)

The pinned GGUF and Transformers configuration both declare **262,144 tokens**, while NVIDIA advertises up to 1M for the product family. Test the shipped configuration first. The bounded GGUF header shows six attention blocks with two KV heads and 128 dimensions per head. The f16 K and V projection is therefore **24 MiB at 4K** and **192 MiB at 32K**, excluding recurrent state, checkpoints, compute buffers and padding. Twenty-three blocks declare recurrent state tensors. The template contains `enable_thinking`, the reasoning marker and tool formatting. Verify their actual rendered controls before asking for any named effort. The existing source registers `nemotron_h_moe`. Native parser, operators, cache numbers and final answers still require a load.

| Order | Comparison | Completion evidence |
|---|---|---|
| 1 | Official Q4_0, one 4K CPU slot, f16 KV, no drafting. Repeat exact English and Hindi paths with thinking off and then on with the runtime cap, if both render. | Full SHA-256, actual loaded device and cache placement, final bytes, control uptake, RAM/commit samples and clean owned exit. |
| 2 | Same weights and slot on the frozen six-file workflow, SQLite interval merge and Python TTL/LRU. Start with the shorter valid effort and compare with a capped thinking arm on the same tasks. | Exact delivered source bytes, honest missing-file answer, first visible final, completion, syntax/format and unchanged isolated behavior. |
| 3 | Same runtime, progressively occupied 8K then 16K/32K. Compare f16 and q8 at a fixed slot; separate all cache changes from optional snapshots and hardware placement. | Measure attention and recurrent state independently. Require a correct changed rule and omission result before increasing occupancy. |
| 4 | After that, compare against Qwen4 and Bonsai in the same owned Continue fixture and then Copilot. Test the optional official MTP head or higher precision separately if storage and hardware permit. | Actual save, test pass and follow-up grounding. Keep specialist text, Hindi and code cases and record unsupported native image generation separately. |

This is a source-reviewed follow-up in the December plan. The sealed 52/58 count and existing ranks describe previously registered workloads.
