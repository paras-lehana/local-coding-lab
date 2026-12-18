# Flint 1.1 intact and expert-pruned comparisons

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Flint 1.1 WS3.5 | Bookings | 0/20 | 0/5 | 5/5 | 0/4 | Wrong rows | 77.7 |
| Flint 1.1 WS2.5 | Bookings | 0/20 | 0/5 | 5/5 | 0/4 | Wrong rows | 149.1 |

Both settings returned the same query. They share one replay result.

**18 December · [Cache clock checks](../../../reports/2026-12-18-ttl-translated-clock.md).** Intact IQ2 on CPU at 2.5 and 3.5 GiB produced identical code. It passed 12/12 traces and 5/5 clock checks, accepted Boolean capacity and retained a value with a NaN lifetime. This result says nothing about pruned weights. The original 34/34 score stays separate. This was a replay of returned code.

**17 December · protected Hindi filename.** 1 exact, 0 other completed, 0 ungraded. The intact Flint 1.1 file took 28.23 s. Keep its result separate from the first Flint release.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**16 December.** Two archived intact cache replies used identical Python.
It rejected Boolean and float capacity and passed fractional expiry.
A NaN TTL made the entry stay readable after the clock advanced.
[Constructor comparisons](../../../reports/2026-12-16-ttl-constructors-across-archive.md)

**14 December ? replay the TTL cache at three capacities.**
Both intact IQ2 residency settings returned the same archived
implementation. It passed all nine larger-cache checks. At capacity 512, 16
inserts used 57,680 traced lines, including expiry scans and an additional
search for the least recently used live entry.
[Per-deployment capacity and behavior results](../../../reports/2026-12-14-ttl-live-capacity-growth-aot.md)

**13 December · compare the exact pagination failures.** Both greedy
residency profiles produced identical code, passed strict compilation and
rejected two valid inputs. The publisher sampler handled those inputs,
failed on explicit `undefined`, and failed strict checking on a union
member access. Both approaches passed 24/26 total checks.
[Archived TypeScript breakdown](../../../reports/2026-12-13-archived-typescript-pagination-comparison.md)

**13 December · sampler behavior grades attached to the exact native runs.**
On the matched Python request, the publisher sampler finished about **40 s**
sooner and passed **4/34**, down from **34/34** with greedy generation.
TypeScript scored **24/26** in both arms. The sampled answer failed strict
compilation and mishandled an explicit `undefined`. The greedy answer compiled
and missed two input cases. The sampled SQLite hit the cap and has no grade.
For the current 4K coding profile, keep greedy as the reference and test the
sampling package with more output room and repeat seeds separately.
[Isolated grades and preserved run identities](../../../reports/2026-12-13-flint-sampler-grades-canonical-adoption.json)

**12 December · run the publisher sampler on matched code requests.** On the same 4K CPU and 3.5 GiB working-set profile, SQLite exhausted **2,048 tokens** in **377.33 s** versus a complete greedy reply in **77.66 s**. Python completed in **116.03 s**, versus **156.41 s**. Its fenced implementation returns the default on live hits. TypeScript took **174.06 s**, versus **88.63 s**. Static review found union member access without narrowing and incorrect handling of an explicit `undefined`. The original greedy grades remain valid, and these new answers still await isolated checks. [Exact settings and response review](../../../reports/2026-12-12-flint11-publisher-sampler-closed.json)

**12 December · two isolated constructor checks.** The unchanged Python answer accepted `True` as capacity and accepted a NaN TTL. The NaN entry remained readable after the test clock advanced **1,000,000 seconds**. This post-review check applies to both byte-identical RAM arms. The original frozen behavior result remains **34/34**. [Isolated constructor diagnostics](../../../reports/2026-12-12-flint11-ttl-constructor-diagnostics.json)

**12 December · register the sampler experiment.** Seven transport controls passed, including rejection before dispatch when the render changed, and preservation of incomplete deadline and clipped cases. The serial runner waits behind the post-Bolt Tandem scope and retains the original admission and stop floors. Report the first observed deliveries and grade only completed, reviewed source. [Exact settings and controls](../../../reports/2026-12-12-flint11-publisher-sampler-queue.json)

**12 December · stage the three sampler comparisons.** The prepared payloads change only temperature **0 → 1.0**, top-p **1.0 → 0.95** and top-k **0 → 20**. They preserve the three exact message sets, seed 73, the 2,048-token answer limit, 128-token reasoning ceiling and 1,200-second deadline of the 3.5 GiB runs. Verify native prompt counts and isolate the returned code after a fresh fit check. The first comparison tests the full sampling package. Per-setting effects and repeat seeds need their own runs. [Exact request and payload hashes](../../../reports/2026-12-12-flint11-publisher-sampler-inputs.json)

**12 December · check the publisher's deployment variants.** Recursive lists seven Flint repositories. The two base checkpoints are Flint and Flint 1.1. No separate Flint Max checkpoint appears in the listing. The original launch's Pro/Max wording refers to Apple chips. Flint 1.1's reference BF16 service uses a B300 or H200, the NVFP4 pack needs a Flint-aware loader, and the INT4 pack targets Apple Silicon through MLX. Keep the pinned GGUFs for the RTX 3080 comparison. The publisher's recommended hard-task output budget is at least 32,768 tokens. The first local sampler comparison keeps the historical 2,048-token answer limit, 128-token reasoning ceiling and 4K slot fixed. A larger-window replay changes capacity and has its own comparison. [Publisher inventory](https://huggingface.co/models?author=RecursiveSI&sort=created) · [Original announcement](https://recursive.com/updates/introducing-recursive-flint) · [Flint 1.1 card](https://huggingface.co/RecursiveSI/flint-v1.1#recommended-generation-settings) · [NVFP4](https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4) · [INT4](https://huggingface.co/RecursiveSI/flint-v1.1-int4)

**12 December · grade intact Flint 1.1’s matched coding replies.** The unchanged Python TTL/LRU body passed **34/34** behavior checks. Its raw Markdown fence failed the source-only requirement. Strict TypeScript compiled and passed **24/26** checks. Its two misses were the valid decimal-string and large page-number cases. The SQLite answer passed **0/20**. The 3.5 and 2.5 GiB arms returned byte-identical answers, so each isolated grade applies to both originals as one shared measurement. The Tandem compiler remained active. [Evidence](../../../reports/2026-12-12-flint11-matched-coding-isolated-grades.json)

**11 December · both compact Flint memory profiles finished the same three coding cases.** At 3.5 → 2.5 GiB, SQLite took **77.66 → 149.14 s**, Python **156.41 → 224.05 s**, and TypeScript **88.63 → 155.23 s**. All three exact inputs and visible answers matched. Both Jobs closed with unchanged monitored events. See the 12 December entry for the isolated grades. [Evidence](../../../reports/2026-12-11-flint11-matched-ws25-ws35-frozen-code-closed.json)

**11 December · compare Flint residency ceilings on the same SQLite request.** Both arms sent the same payload, rendered **109 tokens** and returned identical visible SQL. At **3.5 GiB** the wall time was **77.66 s** and decode **6.72 tok/s**. At **2.5 GiB** it was **149.14 s** and **3.29 tok/s**. This is one interim pair with uncontrolled Windows cache state. The behavior grade remains open. [Exact matched inputs and timings](../../../reports/2026-12-11-flint11-matched-sql-working-set-interim.json)

**11 December · close compact Flint’s 3.5 GiB frozen code arm.** All three answers terminated. SQLite took **77.66 s**, Python **156.41 s**, and strict TypeScript **88.63 s**. Two answers followed the source-only format. The Python answer used a fence and its constructor accepts NaN TTL. The TypeScript answer rejects valid decimal strings and wrongly caps `page` at 100. The Job and monitored event checks passed. The 2.5 GiB arm has fresh admission. The three exact isolated grades wait behind the serial build lane. [Closed native arm and source reviews](../../../reports/2026-12-11-flint11-ws35-frozen-code-cohort-closed.json)

**11 December · compact Flint delivered the first frozen SQLite answer.** The intact IQ2 4K CPU f16 profile at 3.5 GiB resident made visible text after **31.94 s** and finished in **77.66 s** (**6.72 tok/s** decode). The answer met the SQL-only format. Source review found that it groups continuation rows from separate islands under the same NULL key. The untouched answer is queued for the frozen isolated grade after the current serial build lane. Python and TypeScript retain separate outcomes. [Exact timing and source review](../../../reports/2026-12-11-flint11-ws35-frozen-sql-source-review.json)

**11 December · intact Flint 1.1 frozen coding queued.** Run SQLite interval merging, Python TTL/LRU and strict TypeScript with the same concise system message and question bytes used by Mistral Small. Preserve Flint's pinned 4K CPU f16 launch and its 128-token reasoning ceiling. Raise the resident ceiling from 2 to 3.5 GiB and require 7.625 GiB available RAM with 12 GiB commit available before loading. The transport controls passed all three exact cases and rejected a slot overflow and a token-count mismatch. Flint follows the two Magistral arms. [Pinned case and controls](../../../reports/2026-12-11-flint11-iq2-frozen-code-preflight.json)

**11 December · typed final with the same supplied file history.** A value-free typed JSON schema changed the final response from literal file calls to a JSON object. Flint returned it in **331.45 s** with **5/9 facts** and **3/8 grounded citations**. It got retries, enabled, cache directory and Hindi status wrong. It cited the wrong source for cache deletion. The six source names arrived in an unsorted inventory, which failed the strict rubric. Both arms received the same **1,496-token** history and issued zero new tool calls. [Typed replay and field findings](../../../reports/2026-12-11-flint11-iq2-4k-supplied-history-typed-final.json)

## 10 December · linked files at 4K

Intact IQ2 read all six required sources and delivered their exact bodies. It kept calling `read_file` after that. The model read the override file **nine times** and the host instructions twice, for **15 successful reads** in total. It completed 12 tool turns. The thirteenth prompt reached **4,200 input tokens**, and the **4,096-token** slot rejected it with HTTP 400 before prefill. The workflow ended after **902.64 s**, with no final answer to grade. The 2 GiB CPU working-set cap held, and available RAM stayed above **3.49 GiB**. This run used **164.5 MiB** CPU f16 K/V, split into 112 MiB global and 52.5 MiB sliding-window arenas. The owned Job closed with unchanged monitored history. [Closed native result](../../../reports/2026-12-10-flint-iq2-cpu4k-real-linked-files.json)

The queued diagnostic replays the first request that already contains all six file bodies, changing only tool choice to `none`. That checks whether Flint can synthesize the answer from verified history once the client stops offering reads. It has its own score and earns no new discovery credit. A wider window is a separate control because it grants the repeated reads more space. [Planned controls and capacity](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md#next-exact-storage-rotation)

**10 December · supplied-history reply with tool choice disabled.** The native slot consumed **1,496 input tokens** with all six verified file bodies and returned **217 generated tokens** in **284.05 s**. The first visible text appeared at **260.92 s**. It made zero protocol tool calls. The visible text consisted of literal `read_file` markup for all six paths and failed JSON validation. Facts and citations therefore remain ungraded. The next matched replay adds only a schema for the requested field types, with no expected values or citations, to distinguish a format problem from source-grounding quality. [Closed supplied-history result](../../../reports/2026-12-10-flint11-iq2-4k-supplied-history-tool-none.json)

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
