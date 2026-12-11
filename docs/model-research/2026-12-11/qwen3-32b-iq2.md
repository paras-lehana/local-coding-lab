# Qwen3-32B IQ2_XXS on the Windows RTX 3080

This dense checkpoint tests whether a larger Qwen improves coding and instruction retention under the same CPU-only conditions as the 14B control. The compact IQ2_XXS file is a fit and behavior baseline. Higher weight precision and GPU placement are separate trials. [Publisher card](https://huggingface.co/Qwen/Qwen3-32B/tree/9216db5781bf21249d130ec9da846c4624c16137) · [Five exact quantization pins](../../../reports/2026-12-11-qwen3-32b-precision-kv-preflight.json)

The lab verified the complete **9,019,913,536-byte** GGUF against its pinned SHA-256 before launch. llama.cpp `b13016-noprefetch-cpu-qwen4-v1` used one 2K slot, four threads, f16 K/V on CPU, mmap and a **4 GiB** working-set ceiling. The request used greedy sampling. The launcher passed both `--reasoning off` and `enable_thinking=false`. Start took **7.78 s**. The native CPU arena was **512 MiB** for KV and **21.63 MiB** for compute. Windows available RAM reached a low of **4.56 GiB** and peak private commit was **0.73 GiB**. The owned Job closed with the reviewed event history unchanged. [Exact command, artifact and response receipts](../../../reports/2026-12-11-qwen3-32b-iq2-cpu2k-qualification.json)

| Frozen case | Visible result | Wall time | Input and output | Native decode |
|---|---|---:|---:|---:|
| Bare literal | `READY.` added punctuation. Strict comparison fails. | 16.06 s | 19 in, 3 out | 0.276 tok/s |
| Hindi filepath | Exact protected literal. | 47.83 s | 87 in, 6 out | 0.283 tok/s |

The two finished replies establish native response coverage. This profile has no coding score yet. Even **512 output tokens** at the measured short-case rates would take roughly half an hour before file reads or prefill, if that rate held. Start with the exact linked-file packet, a small output allowance marked as a diagnostic, and the same 1,200 s whole-task cutoff for the frozen comparable run. Report any separate extended diagnostic on its own. Compare a higher safely admitted resident ceiling at fixed settings before changing weight precision or reasoning.

**11 December · next native trials queued.** Two 4K one-slot f16 CPU scopes use the same six-file question and bytes, 768 output tokens and 1,200 s, with thinking off. Compare the original **4.0 GiB** resident ceiling against **5.5 GiB** if Windows admits it. Their available RAM entry floors are **8.125** and **9.625 GiB** respectively, with the same **12 GiB** available commit and **3 GiB** running RAM floor. The 4.0 GiB coding scope uses the unchanged SQLite intervals and TTL/LRU Python questions at 2,048 output tokens and 1,200 s per task. The controller records each capacity refusal and continues to other admitted arms. OS cache conditions may differ between scopes. These are exact preflight and queue checks. Native responses and isolated scores remain open. [Condition fingerprints and checked run order](../../../reports/2026-12-11-qwen3-32b-frozen-files-code-preflight.json)

**First native file evidence.** With the 4.0 GiB ceiling and **1,024 MiB** f16 CPU KV, Qwen read `AGENTS.md` and then `.github/copilot-instructions.md`. Their original tool-return bytes match the third request and both frozen files. The first turn consumed **500 input tokens**, took **139.50 s** to prefill and **78.19 s** to generate the tool call. Turn two reused **496 of 724 tokens** and took **69.42 s** to prefill the remainder, then **87.61 s** to generate its call. The final answer and comparison against the higher ceiling remain open. A passive observer is bound to the owned PID, exact command and working-set receipt to measure RAM at exit. [Frozen requests and native timings](../../../reports/2026-12-11-qwen3-32b-iq2-cpu4k-first-file-turns.json)

| Checklist item | Evidence and next step |
|---|---|
| Artifact and smoke | Done. Exact download, native reply hashes, actual output and owned cleanup verified. |
| Linked rules and code | Open. Native rendering preserved a full synthetic `AGENTS.md`; actual reads, omissions, strict source format and isolated code grades remain open. |
| Context | 2K f16 allocation measured. Replay warm and changed-file prefixes with actual occupied input, then compare f16 and q8 at a fixed size. |
| Reasoning and tuning | Off baseline measured. Named effort rendered identically in the template preflight. Verify thinking on with an observable native cap before comparing answers. IQ3, Q4, Q5 and Q6 are pinned, with storage and runtime admission still needed. |
| Model strengths and editor | Exact Hindi path passed one case. Longer Hindi, held-out tasks and a real editor save remain pending. |
| Disposition | Retain the verified IQ2 file for measured code and source follow-ups. Preserve exact restore pins and unfinished checklist items if a later reviewed handoff rotates it. |

[Exact template and synthetic-file preflight](../../../reports/2026-12-11-inkling-budget-and-qwen32-native-render-preflight.json) · [Inkling storage handoff](../../../reports/2026-12-11-qwen4-post-edit-settlement-and-qwen32-transfer-progress.json)
