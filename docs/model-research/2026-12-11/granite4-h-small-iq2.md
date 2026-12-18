# IBM Granite 4.0 H-Small IQ2_XXS

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Granite 4 H-Small | Bookings | 0/20 | 0/5 | 0/5 | 0/4 | Prose or fence in query | 198.9 |

**17 December · protected Hindi filename.** 0 exact, 1 other completed, 0 ungraded. The model transliterated the directory and extension. A literal filesystem lookup would change.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**11 December · exact storage handoff.** The inactive GGUF passed its full hash and restore checks, then was retired to make room for the K2 IQ2_XXS run. The single-file restore pin and incomplete tests remain in the record. [Rotation receipt and restore pin](../../../reports/2026-12-11-k2-iq2-transfer-start-and-native-queue.json)

**11 December · isolated grades closed.** The two unchanged replies scored **0/20** on SQLite interval union and **4/34** on Python TTL/LRU. The grader reached all expected checks. The Python result passed the four invalid-constructor checks and failed all 30 operation traces. Both original replies also failed the source-only requirement. The small 2K/4K cache allocation still makes this checkpoint useful as a hybrid-memory comparison. [Exact reviewed scores](../../../reports/2026-12-11-granite-h-small-iq2-cpu4k-frozen-code-reviewed.json)

**11 December.** The closed 4K coding run returned its SQLite query in **198.88 s** and Python TTL/LRU in **294.95 s**. Both failed the raw source-only requirement. The Python fence parses, but the implementation rejects fractional TTL, evicts by expiry, does not promote cache hits and returns expired values at the boundary. The SQL reply surrounds the query with prose and uses limits that drop intervals. Both original replies are hash-pinned for isolated grading. [Coding delivery and exact review](../../../reports/2026-12-11-granite-h-small-iq2-cpu4k-coding-delivery.json)

**11 December.** The 4K CPU file workflow returned strict JSON in **232.11 s** after reading only **1/6** exact sources. It scored **2/9 facts and 0/8 grounded citations**, failed the answer schema and overstated its read inventory. The first and only returned file was `AGENTS.md`. The **752-token** final request, 64 MiB f16 attention cache, 147.48 MiB recurrent state and **5.86 GiB** minimum available host RAM are independently recorded. The scheduled two-task code screen uses the same 4K launch and the frozen SQLite and Python TTL/LRU prompts at the original 1,200-second per-prompt allowance. Review any completed original source before isolated execution. [Exact delivery and grades](../../../reports/2026-12-11-granite-h-small-iq2-cpu4k-linked-files.json)

Granite H-Small is the 51st trained checkpoint with a locally observed response. The first 2K CPU use is a short qualification of a recurrent hybrid. It establishes actual timing, literal handling and cache allocation. Linked instructions, executable code and longer retention still need their own trials. [Native result and commands](../../../reports/2026-12-11-granite-h-small-iq2-cpu2k-qualification.json)

## Artifact and configuration

The pinned Bartowski file is **8,147,200,640 bytes**, with SHA-256 `f4a0ade9dd13f220416aa3ce34749d7d8538de68c73aa7fdca35128b9acc0fa8`. The full transfer verified under the one-file **5 GiB** disk reserve. Free space after transfer remained **5,982,191,616 bytes**. The single 2K CPU slot uses f16 attention K/V, four threads, mmap without initial prefetch, and a **4.0 GiB** process working-set ceiling. Minimum observed system available RAM was **6.60 GiB**, peak private commit **0.364 GiB**, and load to readiness **4.69 s**. The owned Job closed with unchanged monitored events. [Exact converter revision](https://huggingface.co/bartowski/ibm-granite_granite-4.0-h-small-GGUF/tree/03d2ac577ddf67e3ab67086eb7525eb418d8a31d) · [Transfer rationale](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md#one-compact-granite-trial-before-another-model-rotation) · [Native evidence](../../../reports/2026-12-11-granite-h-small-iq2-cpu2k-qualification.json)

| Case | Input | Output | Whole reply | Exact |
|---|---:|---:|---:|---|
| `READY` | 15 tokens | 2 tokens | **3.485 s** | Yes |
| `logs/आज.txt` | 92 tokens | 21 tokens | **21.015 s** | No. It returned `लोग्स/आज.टेक्स्ट`. |

The second result matters for repos where exact identifier and path bytes must survive a conversation in another language. It tests this IQ2_XXS checkpoint with its default native template. Repeat literal fidelity alongside ordinary Hindi questions and code before interpreting the result as a general language limitation. [Frozen requests and scoring](../../../reports/2026-12-11-granite-h-small-iq2-cpu2k-qualification.json)

## Context and next checks

The loaded CPU runtime measured **32.00 MiB** of attention K/V and **147.48 MiB** of recurrent F32 state for one slot. The four attention layers each have eight K/V heads with 128-wide K and V. That implies about **16 KiB per token** for f16 attention across those layers. This projects **64 MiB at 4K**, **128 MiB at 8K** and **512 MiB at 32K** if the same allocator layout is retained. The same recurrent state size was measured at 2K and 4K. Confirm it at higher slots, including snapshots where enabled. IBM's pinned configuration specifies 128K positions. The converter's longer advertised setting has no local retention score. [Architecture pins and comparative plan](../2026-12-10/context-architecture-backfills.md)

| Checklist | Current disposition |
|---|---|
| Identity and reproducibility | Exact publisher/quantizer pins, verified weights, CPU settings, RAM/commit and closed Job receipt recorded. |
| Native responses | Both requests finished. Exact greeting passed and exact Hindi filename failed. |
| Instructions and file references | 4K received only AGENTS.md and scored 2/9 facts and 0/8 grounded citations. Omission and changed-rule reads remain open. |
| Executable coding | Both frozen answers finished and failed source-only format. Isolated SQL scored 0/20 and TTL/LRU 4/34. The remaining frozen tasks and editor edit are open. |
| Cache and long context | 2K and 4K f16 allocation measured. Repeat and edited histories at larger occupied context, alternate KV and the omission test remain pending. |
| Precision, seeds and specializations | The IQ2_XXS baseline is measured. The publisher Q4_K_M remains a separate precision arm. Additional sampling, held-out work and literal fidelity remain pending. |
| Model disposition | Retain the verified weight for file and code tests. The current short replies establish an observed identity and no overall coding rank. |
