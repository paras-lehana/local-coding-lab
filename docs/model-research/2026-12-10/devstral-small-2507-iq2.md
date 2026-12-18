# Devstral Small 1.1 2507 UD-IQ2_XXS

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Devstral Small 2507 | Bookings | 0/20 | 0/5 | 0/5 | 0/4 | Syntax error | 350.4 |

**17 December · protected Hindi filename.** 2 exact, 0 other completed, 0 ungraded. Each CPU run needed over four minutes for the filename. Check cold input separately from decoding.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**11 December · inspect the unchanged 4.5 GiB final.** The original reply appends a standalone closing fence and fails strict JSON. Its exact opening object earns **6/9 facts** as a separate diagnostic. Endpoint, exact cache path and Hindi status are wrong. The citation field is a list and earns **0/8 grounded pairs**. The model also misspells one path in its read inventory. The original format failure and ungraded canonical facts stay in the matrix. This file is the optional exact disk handoff for Coder 32B; any pending context, code, precision or editor lanes still require their own results after restore. [Object diagnostic](../../../reports/2026-12-11-devstral-4p5-unchanged-object-diagnostic.json) · [Conditional handoff](../../../reports/2026-12-11-qwen25-coder32-scoped-first-trials-preflight.json)

**11 December · finish the matched residency repeat.** With a **4.5 GiB** working-set ceiling, Devstral read the same six files and ended normally in **981.84 s**. The same **640 MiB** CPU KV and exact native arguments were used by the **1.5 GiB** run that reached the **1,200 s** limit. The new 553-character answer begins with a JSON object and has extra data after it. The unchanged final fails JSON validation, so factual accuracy and grounded citations remain unscored. Available RAM and OS file-cache state differed between runs. [Closed 4.5 GiB workflow](../../../reports/2026-12-11-devstral-iq2-cpu-4p5-files-closed.json) · [Earlier 1.5 GiB run](../../../reports/2026-12-10-devstral-iq2-cpu-1p5-files.json)

The last live sample showed the owned process at **4.50 GiB** resident and **6.20 GiB** system RAM available. The Job then closed empty and its process was gone. During the later Granite download, before its first load, Windows had **10.25 GiB** available with the desktop apps left open. The two system-wide samples include other activity between them. [Owned exit and before/after memory evidence](../../../reports/2026-12-11-devstral-owned-ram-release.json)

**10 December 2026.** The verified 6,750,911,712-byte Devstral GGUF is the lab's first low-bit Mistral-family coding candidate. The exact publisher model aims at repository tools and multi-file editing. This installation tests the community IQ2_XXS conversion, with a future Q4 comparison needed to separate model behavior from this compression. [Publisher model card](https://huggingface.co/mistralai/Devstral-Small-2507) · [Pinned quantization](https://huggingface.co/unsloth/Devstral-Small-2507-GGUF/tree/8d0c7eb7bf0142cc3b94c88450eddcc7720e4488) · [Weight hashes and architecture](../../../reports/2026-12-10-mistral-low-quant-gguf-preflight.json)

The first 2K slot runs b13016 on CPU with the dedicated Windows no-prefetch mmap build. It uses f16 K/V, one slot, four CPU and batch threads, a 32-token batch and microbatch, and a 4.5 GiB working-set ceiling. The loader reported **6,430.64 MiB** of mapped model and **320 MiB** of CPU KV. Those process and allocation figures measure different quantities. The expected 4K f16 KV allocation is **640 MiB** before compute buffers. [Admission and exact storage receipt](../../../reports/2026-12-10-devstral-compact-storage-rotation-and-capacity.json)

## First two native replies

| Case | Actual input | Prefill | Whole request | Result |
|---|---:|---:|---:|---|
| Bare greeting | 1,233 tokens | 231.52 s | 236.58 s | Exact `READY` |
| Hindi file path | 1,254 tokens | 231.22 s | 244.14 s | Exact `logs/आज.txt` |

The dedicated listener was ready in **7.27 s**. The owned Job closed with unchanged monitored events. Prefill ran at approximately **5.4 tok/s**, with decode around **0.4 tok/s**. Peak residency reached **4.50 GiB**, peak private commit was **0.50 GiB**, and minimum observed available RAM was **4.12 GiB**. This is the **42nd distinct response-observed checkpoint**. [Exact literal responses, configuration and memory](../../../reports/2026-12-10-devstral-small2507-iq2-cpu-short.json)

The E: NVMe volume reported **zero read operations** during a **60.87 s** window inside the second prefill. This volume-wide warm-run sample covers about one quarter of the Hindi prefill. The text was still processed at about 5.5 tok/s during the sample. CPU work and Windows memory behavior remain relevant even when the measured interval has no E: read traffic. [Volume counter and native receipt](../../../reports/2026-12-10-devstral-small2507-iq2-cpu-short.json)

## System prompt cost

The plain READY request uses a **1,233-token** rendered prompt with the embedded default system text. The same user message renders as **19 tokens** after an explicit concise system message, **30** with the frozen file workflow's system message and **13** with an explicit empty system message. These are native render/tokenizer measurements. The fixed follow-up measures exact greetings and the Hindi path with the three alternatives, then checks instruction delivery against the actual file-workflow result. [Exact prompt render and tokenizer evidence](../../../reports/2026-12-10-devstral-implicit-system-prompt-overhead.json)

## Matched system-message comparison

| Case | Implicit input | Explicit input | Implicit wall | Explicit wall | Exact in both |
|---|---:|---:|---:|---:|---|
| Greeting | 1,233 | 19 | 253.74 s | 14.03 s | Yes |
| Hindi path | 1,254 | 40 | 290.89 s | 25.73 s | Yes |

Both arms used the same 1.5 GiB resident ceiling, single 2K CPU slot, 320 MiB f16 attention KV, model weights, sampler and requests. The explicit arm adds only the system message `You are a coding assistant.` Prefill dropped from **246.75 to 7.95 s** for the greeting and **261.63 to 10.92 s** for the Hindi path. Minimum available Windows RAM was **3.97 GiB** and **4.59 GiB**, respectively for the implicit and explicit arms. Both Jobs closed with unchanged monitored events. The short message is a latency control. File tests still require the real rules and tools. [Four replies and matched launch evidence](../../../reports/2026-12-10-devstral-iq2-cpu-1p5-pair.json)

## Six-file workflow

The CPU 4K Job loaded in **6.23 s** and allocated **640 MiB** of f16 K/V, double the 2K run. Three completed tool turns requested all six files. The last serialized request contained the exact six returned bodies and native prefill reached **1,451 tokens**. Windows available RAM fell to **2.89 GiB**, crossing the 3 GiB running floor and stopping the Job after **522.64 s** of workflow time. No final answer was available to score. Peak resident memory was **4.50 GiB** and peak private commit was **0.82 GiB**. The monitored event history stayed unchanged. [Exact tool paths, native prompt and stop receipt](../../../reports/2026-12-10-devstral-small2507-iq2-cpu-files.json)

At 1.5 GiB resident the new 4K run reached the same **1,451 input tokens** with all six exact sources. A 20.37 s decode sample recorded **832 MiB/s** of reads across E:, **0** additional process-accounted read bytes and **5.10 million** process page faults, including soft faults. Available system RAM was **4.31 to 4.34 GiB** at the endpoints. The mapped weights can generate memory-manager activity independently of process-accounted read I/O. This sample cannot attribute the volume reads to one process. Repeat the same source request at the next admitted higher resident cap to check whether the disk traffic and time to a correct final improve. [Bounded volume sample](../../../reports/2026-12-11-devstral-1p5-six-source-volume-window.json)

The 1.5 GiB retry closed at **1,200.14 s** with **162 visible characters**, an opening JSON brace and no terminal answer. First visible text arrived at **783.94 s** after the workflow began. System RAM stayed at or above **4.07 GiB**. It held the same **640 MiB** K/V allocation and reached the same exact file inputs as the larger-cap run. This profile demonstrated file retrieval but did not deliver a gradable answer under the common time limit. The next useful controls are a moderately higher working set at fresh admission and a separate supplied-history replay that can spend the full allowance on the answer. [Closed compact file run](../../../reports/2026-12-10-devstral-iq2-cpu-1p5-files.json)

## First frozen coding reply

**11 December · decode volume sample.** During the same model's TTL/LRU decode at **1.5 GiB resident**, a 20.10-second window recorded **248 KiB** and **four reads** across E:. Windows reported **9.18 to 9.23 GiB** available, and process page faults still increased by **11.03 million**. The earlier six-file window recorded **832 MiB/s** at roughly 4.3 GiB available. Workload and desktop memory differed between the two windows. The process fault counter alone cannot measure storage traffic. [TTL/LRU volume evidence](../../../reports/2026-12-11-devstral-ttl-lighter-memory-volume-window.json)

Three Windows samples during native TTL/LRU decode showed **7.37 to 7.52 GiB available**. Of that, **5.36 to 5.51 GiB** was standby memory. The sum of standby and free/zero pages agrees with the available counter within **224 KiB**. Devstral used about **1.50 GiB resident** and **0.81 GiB private commit** in this window. The queued six-file repeat retains the same 4K CPU f16 configuration and tests the largest admitted working-set ceiling among **4.5, 3 and 2.5 GiB**. It preserves the running RAM floor and records admission separately. [Windows counter samples](../../../reports/2026-12-11-devstral-windows-memory-counter-window.json)

Devstral returned a source-only SQLite answer in **350.41 s**, with **117 input tokens**, **57 generated tokens** and first visible text at **25.86 s**. The returned WITH clause follows GROUP BY, and the endpoint grouping does not implement the required interval merge. The exact original reply is pinned for isolated execution after the native queue. The Python TTL/LRU request has started. [Exact SQL source review](../../../reports/2026-12-11-devstral-iq2-coding-sql-source-review.json)

Devstral's compact TTL/LRU request reached the **1,200 s** deadline with **1,453 visible characters** and one opening code fence. The last native counter was **351 generated tokens**. The incomplete stream has no behavior grade. The same owned Job delivered the reviewed SQLite reply and then closed cleanly. [Closed frozen-code Job](../../../reports/2026-12-11-devstral-iq2-compact-frozen-code-closed.json)

**11 December · isolated SQLite grade.** All 20 frozen checks ran on the exact source and **0/20** passed. The separate 4.5 GiB resident test returned to the original six-file question after a fresh admission measured **9.01 GiB** available RAM. Its 1.5 GiB predecessor delivered all six exact sources but did not complete the answer. [Isolated SQLite grade](../../../reports/2026-12-11-devstral-iq2-sql-isolated-grade.json) · [Original six-file test](../../../reports/2026-12-10-devstral-iq2-cpu-1p5-files.json)

**11 December · measured disk traffic during the matched final turn.** Both runs used identical native arguments, received all six exact sources and processed the same **1,451 input tokens**. Only tool-call IDs differed in the serialized request. E: averaged **832 MiB/s** of reads during a 20.37 s decode sample at 1.5 GiB resident. It recorded **zero reads** in 20.75 s at 4.5 GiB resident while the response stream continued and the process recorded **12.27 million page faults**. Available RAM differed between samples, at **4.31–4.34 GiB** and **6.51–6.59 GiB**, respectively, and Windows' file cache was retained. The volume counters identify the I/O difference in these windows. A repeat at common available RAM is needed to estimate the effect of the cap itself. [Matched counter receipts](../../../reports/2026-12-11-devstral-matched-final-residency-volume.json)

## Checklist

| Item | Current evidence |
|---|---|
| Identity and provenance | Full weight SHA-256 verified on transfer. The pinned GGUF declares 40 layers, 32 query heads, 8 KV heads and 131,072-token native context. |
| Short-request qualification | Done for the implicit and concise explicit system variants. Empty and fixture-specific prompt variants have renderer evidence and await separate literal replies. |
| Instructions and actual files | Six exact tool results reached a 1,451-token native request at both caps. An earlier 4.5 GiB scope stopped on RAM. The later matched 4.5 GiB run completed with invalid JSON, and the 1.5 GiB attempt reached the cutoff with a partial answer. Facts and citations remain ungraded. |
| Executable coding | SQLite delivered an unchanged source-only query with a syntax defect and scored 0/20 at 1.5 GiB resident. TTL/LRU ended at the 20-minute deadline with an unfinished code fence. TypeScript, JavaScript and expanded coding coverage remain open. |
| Context and memory | 320 MiB CPU f16 attention at 2K and 640 MiB at 4K. The 4K prefill reached 1,451 actual tokens. Cache precision, higher occupancy and changed-rule reuse require matched trials. |
| Precision and tuning | Initial UD-IQ2_XXS CPU scope. Q4 weights, CPU q8_0 KV and GPU placement each need an independently admitted profile. The embedded template lacks Qwen-style effort controls. |
| Advertised strengths | Measure actual tool calls and exact multi-file editing. The source checkpoint is text-only. |
| Live VS Code | Pending selected model, exact file inputs, accepted scoped save and changed-rule reread. |
| Decision and reproducibility | Compare its valid completed files and bug rate to Qwen4, Bonsai and Flint. Keep artifact revisions and disk restoration links on the model record. |

The [matched Mistral-family rollout](mistral-family-low-bit.md) covers the planned Mistral Small 3.2 and Magistral Small 1.2 comparisons.

**11 December · recovery pin revalidated.** A read-only check confirmed the installed GGUF is a regular single-link E: file with **6,750,911,712 allocated bytes**, absent from six checked deployment configurations. The immutable remote listing and bounded restore range still match the verified weight identity. This is a disk option for the next Coder 32B review. The current file and its untested conditions remain in place. [Exact handoff probe](../../../reports/2026-12-11-qwen25-coder32-immutable-handoff-probe.json)

## Order for the next Devstral settings

1. The matched default and concise controls are complete. Repeat the literal comparison for the empty and fixture-system variants at the same 2K slot, working-set cap, seed and output limit. Keep the actual rules in the coding and linked-file tests.
2. Repeat the 4K linked-file fixture at fresh admission for a visible final, then test omission and a changed rule. Keep the current six exact file deliveries and RAM stop as independent evidence. A replay supplying the exact six original bodies in one request can isolate final-answer quality while retaining the measured live tool result.
3. Keep f16 K/V and compare the two Flash Attention settings first. If the runtime admits the kernel, pair f16 and q8_0 on the same slot and actual input. Extend the best profile to occupied 8K and to a longer history with a changed rule. Record allocated KV, actual occupied tokens and sampled Windows residency separately.
4. Test the same frozen code suite and a real saved Continue change. Compare the original output and isolated execution, including exact paths and syntax. Repeat with a verified Q4 artifact when its complete disk budget fits. Keep the IQ2_XXS scores associated with this exact variant.
