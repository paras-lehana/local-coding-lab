# Flint 1.1 intact and expert-pruned comparisons

## 10 December · linked files at 4K

Intact IQ2 read all six required sources and delivered their exact bodies. It kept calling `read_file` after that. The model read the override file **nine times** and the host instructions twice, for **15 successful reads** in total. It completed 12 tool turns. The thirteenth prompt reached **4,200 input tokens**, and the **4,096-token** slot rejected it with HTTP 400 before prefill. The workflow ended after **902.64 s**, with no final answer to grade. The 2 GiB CPU working-set cap held, and available RAM stayed above **3.49 GiB**. This run used **164.5 MiB** CPU f16 K/V, split into 112 MiB global and 52.5 MiB sliding-window arenas. The owned Job closed with unchanged monitored history. [Closed native result](../../../reports/2026-12-10-flint-iq2-cpu4k-real-linked-files.json)

The queued diagnostic replays the first request that already contains all six file bodies, changing only tool choice to `none`. That checks whether Flint can synthesize the answer from verified history once the client stops offering reads. It has its own score and earns no new discovery credit. A wider window is a separate control because it grants the repeated reads more space. [Planned controls and capacity](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md#next-exact-storage-rotation)

## 10 December · intact first replies

Intact Flint 1.1 became the **50th** distinct checkpoint with a native reply. The full **11.09 GiB** UD-IQ2_XXS used a single 2K CPU f16 slot with four threads, mmap, no initial prefetch, no GPU compute and a **2.0 GiB** resident ceiling. The exact load had **6.00 GiB** available RAM and **25.24 GiB** available commit. Native readiness took **6.14 s**, peak resident memory was **2.00 GiB**, and RAM availability stayed at or above **3.74 GiB**. The full monitored history matched across the owned Job. [Native results and command](../../../reports/2026-12-10-flint-cpu2k-low-post-watchdog-native.json)

| Literal | Total | First visible | Output tokens | Exact |
|---|---:|---:|---:|---|
| English `READY` | 14.66 s | 14.41 s | 45 | Yes |
| Hindi `logs/आज.txt` | 28.23 s | 26.92 s | 74 | Yes |

The 128-token reasoning ceiling activated twice without an exhaustion event. Both visible answers were exact and separate reasoning was present. The f16 attention arenas measured **56.0 MiB** for global attention and **52.5 MiB** for sliding attention. This is a good fit and first reason to test the intact model on real code. The earlier original Flint remains the checkpoint behind the **11/12** broad coding result. The new release still needs its own file-grounding, coding, recovery and occupied-context results. Use the same intact IQ2 prompts on REAP50 when storage admits it. [Original Flint coding comparison](../../model-comparison.md)

**10 December 2026.** Recursive lists Flint 1.1 as a separately post-trained release with **39.8B total** and about **2.5B active** parameters. The current publisher listing provides Flint and Flint 1.1. The requested name Flint Max remains unresolved. Use the explicit M18 Flint 1.1 checkpoint for the next comparison. [Publisher model card](https://huggingface.co/RecursiveSI/flint-v1.1) · [Publisher artifact listing](https://huggingface.co/models?author=RecursiveSI&sort=created)

| Candidate | Exact file size | What this trial measures |
|---|---:|---|
| Intact Unsloth UD-IQ2_XXS | 11.09 GiB | Full expert pool as the first fitting memory control and the matched comparator for pruned IQ2. |
| Intact Unsloth UD-IQ3_XXS | 13.58 GiB | Higher precision with the same expert count. Use it after the same-bit comparison when fresh CPU and storage admissions fit. |
| Intact GGML Q4_K_M | 21.78 GiB | The existing M18 higher-precision candidate. It needs a larger transfer and residency budget. |
| REAP50 IQ2_XXS | 6.13 GiB | Community artifact with 128 of the original 256 routed experts retained per MoE layer. Run the same source-heavy and code tests as intact IQ2. |
| REAP50 Q3_K_XL | 9.52 GiB | Higher-precision pruned control. Its own matched intact Q3_K_XL comparison needs more space. |

The exact filenames, converter revisions and full remote hash pins are recorded together. The sizes describe weights on disk. Host residency, GPU buffers and occupied context require running measurements. [Verified converter byte counts](../../../reports/2026-12-10-flint11-reap50-and-intact-artifacts.json)

The matched IQ2 headers both declare **49 blocks**, **six routed experts per token**, **262,144** context and the same exact chat template. The pruned header keeps **128 routed experts** per layer, compared with **256** intact. The other selected metadata matches. The full intact transfer passed its hash. Its first 2K scope deferred before starting a native process at **7.74 GiB** available RAM, against **8 GiB**. The pruned transfer was **2.71 GiB** short of its disk requirement and did not start. A smaller CPU-only retry is queued for the intact weight. [Matched headers](../../../reports/2026-12-10-flint11-intact-reap-matched-headers.json) · [Measured capacity](../../../reports/2026-12-10-flint11-intact-and-reap-admissions.json)

The derivative's author measured **134/164 HumanEval+**, **237/378 MBPP+** and **108/130 LiveCodeBench** at pruned IQ2. The intact IQ2 file gave **145**, **290** and **123** passes on those suites. The same-bit comparison lost **11, 53 and 15** solved cases after pruning. The evaluation used single attempts and a **32,768-token** output ceiling. This is external coding evidence. Our linked-instruction, Hindi path, changed-rule, and real editor requirements remain open for both files. [Author’s exact derivative card](https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF/blob/da05e329748e8fe11a9a974cb68f3bf4811627ca/README.md)

The related pruning paper studied Qwen3.6 and Gemma 4. Its best selection strategy differed between the two, and its experiments found an advantage over whole-model quantization only when the compressed full model needed fewer than three bits per weight. Treat this as a hypothesis for choosing controls. The Flint derivative's measured losses give a direct reason to test original and pruned weights at the same precision. [Primary pruning study](https://arxiv.org/abs/2607.16721)

1. Qualify intact IQ2 on the exact short greeting and Hindi filename, then the six-file workflow, withheld-source check and concurrent tool-call parsing. Flint's publisher sampler is temperature 1.0, top-p 0.95 and top-k 20. Record any alternative bounded reasoning policy separately. [Publisher settings](https://huggingface.co/RecursiveSI/flint-v1.1#recommended-generation-settings)
2. Pair the same requests and native runtime with REAP50 IQ2 after exact disk admission. Verify both actual expert counts, context limits, tool template and source bytes. Measure prompt processing, visible output latency, malformed calls and exact citation accuracy before ranking.
3. Run the shared code suite and one independently labelled repair turn on actual grader feedback. Compare IQ3 or Q4 intact at a fitting budget. Reuse the exact same quant source for any pruning attribution.
4. Evaluate presence penalty 0 and 0.5 on repeated ordinary code and source tasks with matched seeds. The derivative's repetition evidence came from a different prompt set, and its eight-run coding check is too small for a general accuracy conclusion. [Author’s repetition measurement](https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF/blob/da05e329748e8fe11a9a974cb68f3bf4811627ca/README.md)

Keep the pruned artifact available as a separate configuration within the Flint 1.1 comparison. The RTX 3080 has 10 GiB installed, while recent desktop samples exposed about 6.1 GiB free. Begin with guarded CPU placement and measure the native cache. A later CUDA run needs current GPU recovery evidence and its own fit check. The intact model is the first candidate for instruction-heavy coding quality.
**10 December · post-restart intact retry.** The fresh CPU LFM3 witness returned `READY`. At Flint's actual load boundary Windows reported **6.73 GiB** available against **7.0 GiB** for the 3.0 GiB resident condition. No process started in that fresh Flint scope. An earlier separate 3.0 GiB process opened a stream but hit a resource-monitor stop, closed and produced no final. Keep its first-response gate open and retry after an admitted sample. [Before-load evidence](../../../reports/2026-12-10-inkling-exact-rotation-and-flint-admission.json) · [CPU recovery](../../../reports/2026-12-10-lfm3-q4-cpu-post-watchdog-witness.json)
