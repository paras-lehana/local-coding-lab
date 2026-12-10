# OpenAI gpt-oss-20b · native MXFP4 and Harmony

The pinned ggml conversion is **12,109,566,624 bytes**. OpenAI's weights use MXFP4 for the MoE portion, so this is the native low-precision reference for the checkpoint. The verified GGUF header declares 24 blocks, 32 experts with four used per token and 131,072 tokens of model context. It embeds a Harmony chat template with a `reasoning_effort` control. The installed CPU build's source contains the architecture and the x86 MXFP4 dot-product function. Native loading on this host remains open. [OpenAI model and instructions](https://huggingface.co/openai/gpt-oss-20b) · [Harmony renderer](https://github.com/openai/harmony) · [Artifact and runtime preflight](../../../reports/2026-12-10-gpt-oss20b-mxfp4-harmony-preflight.json)

| Test | Held constant and measured |
|---|---|
| First 2K CPU qualification | Use one f16 slot, no-prefetch mmap and the embedded Harmony template. Check exact English and Hindi literals with low effort. Verify the actual templated effort and visible/reasoning boundaries. |
| Effort and budgets | Compare low, medium and high on the same six-file and frozen coding prompts at matched sampling and total-token budgets. Record actual prompt channels, generated thought and final, raw tool JSON, and ceiling/deadline outcomes. An extra-high alias earns no separate row unless the native render changes. |
| Real tools and final-only | Require exact file returns and exact citations through normal tool turns. Then compare the supplied-source final with and without a typed schema. A clean Harmony final and read receipts are independently scored. |
| Context and editor | Test 4K/8K occupied context, middle edit and omitted source after the initial gates. Use a separate qualified CUDA profile for any GPU result. The full 11.28 GiB artifact exceeds the card's 10 GiB before runtime overhead. |

The native transfer plus the E: reserve needs **23.78 GiB** free. Keep the specific restoration and remaining test cells for any older weight that rotates. Vision and native image generation are outside this text checkpoint's supported scope. [Pinned ggml weight](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/tree/41e8a94d15d62070b36cf4553a0250717ecf46b8)
