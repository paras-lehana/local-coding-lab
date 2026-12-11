# Mistral Small 3.2 24B Instruct 2506 · UD-IQ2_XXS

**11 December · observe the archived final-only prefill.** The identical six-source history is replaying with generation tools disabled and a **3.5 GiB** resident cap. During one **20.50 s** window, native prefill advanced from **1,344 to 1,472** tokens with **zero E: volume reads** and **4.83 million process page faults**. Available RAM was **5.82–5.86 GiB**. The sampling phase and counters show that heavy process fault counts can coexist with zero observed model-volume reads. Repeat the counters during the deduplicated arm. The archived answer and quality comparison are open. [Matched token design](../../../reports/2026-12-11-mistral-small32-native-tool-dedup-token-cost.json) · [Observed archived prefill window](../../../reports/2026-12-11-mistral-archived-final-only-cpu-prefill-window.json)

The archived arm's first visible text arrived at **484.36 s**, after the native log confirmed **2,455 input tokens**. The end marker was still absent at this checkpoint. A passive observer waits for the deduplicated arm at approximately the same processed-token position as the earlier counter window. It verifies the running process and exact replay before reading disk and process counters. The response verifier assigns a supplied-history grade only to a complete final. [Archived prompt and measurement baseline](../../../reports/2026-12-11-mistral-archived-final-only-cpu-prefill-window.json)

**11 December · matched retry.** The next 4K arm keeps the original native arguments, six files, user prompt, tool schema and deadline. The only initial request change is a system instruction to read `AGENTS.md` first and follow its links. The controller waits behind Qwen3-32B. The paired result will distinguish the effect of that explicit instruction from this model's earlier default file behavior. [Queue and original attempt](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md)

**11 December.** The 4K file workflow finished in **830.11 s** without any tool call. The final failed the JSON check, so the fact and citation grades are unset. Native CPU KV was **640 MiB** and minimum system available RAM was **6.29 GiB**. The archived first request contains the same explicit benchmark system message and user prompt as the comparison. The model's native template remained at its reviewed deployment setting. Compare a focused instruction to open the main router in a future arm, with the six file bodies and limits held fixed. [Exact closed workflow](../../../reports/2026-12-11-mistral-small32-iq2-cpu4k-linked-files.json)

**11 December.** The 4K CPU scope keeps the first literal trial's **3.5 GiB** resident ceiling and the default template. It starts after the dedicated Qwen4 editor attempt, with **7.625 GiB** available RAM and **12 GiB** available commit required at admission. The six-file fixture and limits match the family comparison. Artifact and launch preflight passed. The finished source attempt is above. Executable code and editor behavior remain pending. [Run order](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md#next-model-after-the-owned-editor-trial)

**11 December · Mistral Small short-system comparison.** At the same **1.5 GiB** resident ceiling and **320 MiB f16 CPU KV**, adding the concise system message kept both replies exact. Greeting input fell from **565 to 21 tokens** and latency from **116.42 to 21.84 s**. Hindi input fell from **586 to 42 tokens** and latency from **137.86 to 45.19 s**. These short prompts establish template overhead on a second model. The later 4K source workflow is reported above. Coding remains open. [Matched Mistral evidence](../../../reports/2026-12-10-mistral-m39-cpu2k-1p5-system-pair.json)

**10 December · compact default arm.** The same 2K CPU f16 requests passed both exact literals at a **1.5 GiB** resident ceiling. The greeting rendered **565 input tokens** and took **116.42 s**, with **110.70 s** in prefill. The Hindi path took **137.86 s** on **586 input tokens**. Native KV remained **320 MiB**. The next explicit-system attempt stopped in review because the launcher resolved the old receipt relative to the new output directory. It sent no prompt. The corrected review path preserves the completed default arm and queues the three missing Mistral arms after the active work. [Closed default-arm receipt](../../../reports/2026-12-10-mistral-m39-cpu2k-1p5-default.json)

| Identical 2K literal requests | 3.5 GiB resident cap | 1.5 GiB resident cap |
|---|---:|---:|
| Minimum Windows available RAM during each run | 8.72 GiB | 4.50 GiB |
| CPU KV allocation | 320 MiB | 320 MiB |
| English prefill / total | 108.10 / 113.13 s | 110.70 / 116.42 s |
| Hindi prefill / total | 115.94 / 128.69 s | 116.39 / 137.86 s |

The command and semantic request bytes matched. The smaller cap fit the busier Windows session and preserved both answers. The runs used different desktop headroom, so this pair supports the smaller profile for these literals. Sustained file workflows and a causal estimate of the speed cost still need matched measurements. [3.5 GiB native receipt](../../../reports/2026-12-10-mistral-small32-iq2-cpu2k-compact.json) · [1.5 GiB native receipt](../../../reports/2026-12-10-mistral-m39-cpu2k-1p5-default.json)

Mistral Small is the general-purpose sibling in the dense 24B comparison with Devstral Small 1.1 and Magistral Small 1.2. The publisher emphasizes improved instruction following, reduced repetition, function calling and vision. The pinned low-bit GGUF can qualify the text path. The matching projector and the higher-precision weights are separate tests. [Publisher](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506) · [Matched family and template review](mistral-family-low-bit.md)

The complete **6.29 GiB** community weight passed SHA-256. The first scope stopped before loading at **7.78 GiB** available RAM against its **8 GiB** requirement. Its smaller retry on b13016 used one 2,048-token CPU slot, f16 K/V (**320 MiB**), four generation and batch threads, mmap with initial prefetch disabled, a **3.5 GiB** resident ceiling and no GPU compute. Ready time was **6.48 s**. Peak residence was **3.50 GiB** with **8.72 GiB** minimum available host RAM. The owned Job closed and monitored events matched. [Preload deferral](../../../reports/2026-12-10-mistral-small32-iq2-cpu2k-preload.json) · [Exact retry and native receipts](../../../reports/2026-12-10-mistral-small32-iq2-cpu2k-compact.json)

| Cold exact-literal request with embedded default system | Native input | Total | Prefill | Output | Result |
|---|---:|---:|---:|---:|---|
| English `READY` | 565 tokens | 113.13 s | 108.10 s | 3 tokens | Exact |
| Hindi `logs/आज.txt` | 586 tokens | 128.69 s | 115.94 s | 6 tokens | Exact |

Both requests ended normally. Decode averaged about **0.40 tok/s**. The built-in system prompt accounts for most of the first wait; decoding three tokens accounted for less than five seconds of the measured English request. Compare the same prompts with one short explicit system message before attributing that delay to the model's reasoning. Both responses scored **2/2** at this precision, with no separate reasoning text. The literal check places no demand on true tool use, fidelity over multiple turns or code correctness.

| Remaining check | Planned control |
|---|---|
| System and setting isolation | The explicit concise pair is measured. Try the publisher's sampler as a separate arm and record prompt tokens, prefill, first visible answer, decode and exact format. |
| File grounding | The first native 4K run read 0/6 exact sources and returned invalid JSON. Compare an explicit main-router tool instruction, then test the middle-rule change and omission. |
| Shared coding and editor | Run the original frozen tasks and their regression tests in isolation. Save and verify an actual edit through the dedicated VS Code workbench when this native profile is admitted. |
| Vision and occupied context | Verify the supported projector with matched screenshot-and-omission requests. Measure loaded allocation and actual retained rule at 2K, then at 4K and 8K. |
| Precision | Pair the pinned Q4_K_M with the tested IQ2_XXS at matched settings after storage admission. |
