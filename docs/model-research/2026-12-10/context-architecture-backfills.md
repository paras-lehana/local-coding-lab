# Context backfills for the 64 GiB Windows host

The first purpose of these three candidates is to test what happens when the same six-file and edited-history task runs on dense attention, a recurrent hybrid, and a sparse attention model. The exact GGUF prefixes and converter revisions passed the remote check. The installed llama.cpp source recognizes each architecture. Full transfers, backend load and actual response scores remain open. [Exact hashes and source pins](../../../reports/2026-12-10-granite-qwen32-k2-pinned-backfill.json)

| Checkpoint | First variant | Minimum E: free with existing reserve | First distinguishing test |
|---|---|---:|---|
| IBM Granite 4.0 H-Small, 32B / 9B active | IQ2_XXS, 7.59 GiB | 20.09 GiB | Measure attention K/V and separate recurrent snapshots through identical 4K and 8K cold, repeated and edited histories. Verify exact instructions and citations before trying a higher quant. |
| Qwen3-32B dense | IQ2_XXS, 8.40 GiB | 20.90 GiB | Pair capped thinking and off in the same 4K slot. Compare the short and six-file fixtures against Qwen3-14B, preserving the quant difference. |
| IFM K2 Horizon MoVA 36B / 4B active | Publisher Q4_K_M, 20.83 GiB | 33.33 GiB | Verify native choice of reasoning marker and exact file tool wire. Compare repeated and edited 8K history with Qwen4 and the hosted/model-card claims kept separate. |

## Granite 4.0 H-Small

**11 December · first native qualification closed.** Granite returned exact `READY` in **3.485 s** and transliterated the path in the Hindi literal test. At 2K the CPU runtime measured **32 MiB** of attention KV and **147.48 MiB** of recurrent state. The 4K shared file-test scope is queued. [Standalone Granite report](../2026-12-11/granite4-h-small-iq2.md)

**11 December · pin the compact qualification and linked-file follow-up.** The idle archive release made **14.13 GB** available before transfer, above the **13.52 GB** threshold for one pinned IQ2_XXS GGUF and a **5 GiB** reserve. The transfer is in progress. The first 2K CPU scope will verify two short replies and actual cache allocation. A queued 4K follow-up requires a verified visible reply from that scope, preserves its resident ceiling and native command except for context size, and reuses the Devstral six-file question, source bytes and rubric. That follow-up checks actual reads, final JSON and cited facts. [Storage evidence](../../../reports/2026-12-11-verified-runtime-archive-space-recovery.json) · [Admission rationale](../../tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md#one-compact-granite-trial-before-another-model-rotation)

IBM's pinned `config.json` sets **131,072** positions, **four** attention layers and **36** Mamba layers. The community GGUF advertises **1,048,576** tokens. Use 128K as the publisher configuration for capacity reporting. Measure smaller actual occupied inputs first. The four attention layers should use substantially less attention K/V than a 64-layer dense model at the same head geometry. Native allocation must still include recurrent state and checkpoint snapshots. Assess factual freshness after a middle edit and `UNKNOWN` when a mandatory file is omitted. Start with the normal template, whose inspected fields do not advertise a Qwen-style thinking switch. [IBM pinned config](https://huggingface.co/ibm-granite/granite-4.0-h-small/resolve/b8c0982bab7fde4eb48110f5a069527c008fab39/config.json) · [IBM model card](https://huggingface.co/ibm-granite/granite-4.0-h-small)

The exact template's offline b13016 render preserved the source body and whitespace. Null and empty tool-call content rendered identically. The explicit developer instruction also survived. The serialized model prompt omitted the client call ID, so start with one file tool per turn and verify parallel association separately. Removing the tool response removed its source text. Native file retrieval and answer quality remain open. [Offline prompt and tool evidence](../../../reports/2026-12-10-granite4-hsmall-tool-render.json)

## Qwen3-32B dense

The model card and all five inspected GGUF headers specify **32,768** native context. The pinned upstream Transformers config sets `max_position_embeddings` to **40,960**. Use the GGUF and installed runtime to size the baseline. Qwen documents YaRN for up to **131,072**. A scaled run gets its own settings and retention tests. [Qwen publisher guidance](https://huggingface.co/Qwen/Qwen3-32B) · [Pinned Transformers config](https://huggingface.co/Qwen/Qwen3-32B/blob/9216db5781bf21249d130ec9da846c4624c16137/config.json)

**11 December · dense precision and CPU cache controls.** Bounded reads checked five exact artifacts from the same converter revision, including IQ2_XXS, IQ3_XXS, Q4_K_M, Q5_K_M and Q6_K. Each exposes the same 64 full-attention blocks, eight KV heads, K/V dimension of 128, 707 tensors and chat-template hash. IQ3 adds **3.54 GiB** of weight storage over IQ2. Q4 adds **10.00 GiB** over IQ2, with **30.90 GiB** total free required under the regular reserve. Q6 requires **37.54 GiB** free. E: had **6.20 GiB** free at the preflight. The separate scoped IQ2 handoff remains conditional. Prefer a one-pack rotation with pinned re-download paths once the existing weights have a reviewed record. [Exact sizes, checksums and bounded headers](../../../reports/2026-12-11-qwen3-32b-precision-kv-preflight.json) · [Scoped IQ2 storage route](../../../reports/2026-12-11-inkling-qwen32-scoped-storage-route.json)

| Configured one-slot context | f16 K/V payload | q8_0 K/V payload | q4_0 K/V payload |
|---|---:|---:|---:|
| 2K | 512 MiB | 272 MiB | 144 MiB |
| 4K | 1,024 MiB | 544 MiB | 288 MiB |
| 8K | 2,048 MiB | 1,088 MiB | 576 MiB |
| 32K | 8,192 MiB | 4,352 MiB | 2,304 MiB |
| 128K with separate scaling qualification | 32,768 MiB | 17,408 MiB | 9,216 MiB |

These are projected attention tensor payloads. They do not include allocator overhead, saved snapshots or weights. The actual Qwen3-14B control reported **640 MiB** f16 at 4K, so the dense 32B's expected attention payload is **1.6×** that result under the same slot and dtype. A quantized V cache requires Flash Attention in the pinned runtime. Confirm support on the actual CPU or CUDA path and retain a matched f16 Flash Attention control. [Measured Qwen3-14B reference](../../../reports/2026-12-11-qwen3-14b-iq3-2p0-matched-thinking-files.json)

1. After the queued 2K CPU IQ2 qualification, test the frozen six-file and SQL/TTL requests at one 4K f16 slot. Match off and thinking with a runtime 256-token reasoning budget, keeping seed, output allowance, resident ceiling and batches fixed. Check the original wire and measured reasoning delivery. The template supports `enable_thinking` and has no native `xhigh` setting. Only widen the cap after measuring a finished answer or a reproducible budget failure.
2. With that quant and one verified effort, match f16 and q8_0 K/V at 4K using the same approximately 1K and 3K actual input. Record allocated versus occupied KV, available physical RAM and private commit across load, cold input, repeat and middle edit. Keep q4_0 as a separate quality arm. Advance 8K and larger only with actual processed tokens, retained source freshness and clean memory admission.
3. After the source and code screen, use IQ3_XXS as the next one-file precision step if Q4 storage is unavailable. Compare Q4_K_M and Q6_K when they can be admitted. Keep the selected cache, rendered effort and frozen task run fixed to test the weight effect. Keep the publisher's sampler as a separate comparison from deterministic settings.

The two remaining 32B Qwen2-family checkpoints have same-converter IQ2_XXS files within **832 bytes** of each other. Qwen2.5-Coder-32B-Instruct takes **9,028,250,592 bytes** and DeepSeek-R1-Distill-Qwen-32B takes **9,028,249,760 bytes**. Both need about **20.91 GiB free** with reserve. The two exact prefixes identify `qwen2`. Compare deterministic Python, SQLite and TypeScript answers at the same native slot and time budget, then test the R1 reasoning policy separately. This holds disk footprint nearly constant while comparing the coding and reasoning checkpoints. [Exact pair and transfer pins](../../../reports/2026-12-10-dense-coder32-r1-distill32-lowbit-alternatives.json)

## K2 Horizon MoVA

The exact publisher Q4 header declares **524,288** context and marks both `enable_thinking` and `reasoning_effort`. The publisher's public series begins at Q4_K_M for this final checkpoint. Native effort parsing, tool routing and the memory curve still require testing. K2 follows the smaller architecture pair if fresh storage supports the full artifact. [Publisher model](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) · [Exact publisher conversion](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B-GGUF/tree/ee39be74ac2cfe841af7895b5a420a105ad1b9a8)

The publisher uses high effort, temperature 1.0 and top-p 0.95 and lists XML, typed XML and JSON tool formats. The first local 2K diagnostic keeps the lab's deterministic short prompts and a 128-token thinking ceiling. Compare the publisher sampler and each actual tool serialization after the first supported native load. [Publisher API settings](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B#api-usage)

The backfill worker is queued after the already staged candidates' compact retries. It checks the exact weight and current E: free bytes independently for each candidate. Each short CPU trial uses a single 2K slot, a fresh RAM and commit sample and a fixed 600-second request limit. Longer occupied-context and higher-precision work follows the first real response.
