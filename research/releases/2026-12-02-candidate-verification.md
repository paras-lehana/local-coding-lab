# 2 December 2026 candidate verification

Later execution update: [Dhir's measured CPU diagnostic](../../docs/model-research/2026-12-02/dhir-measured.md)
now contains reviewed results. This release-research record retains its dated
preparation checkpoint; follow the living plan for current execution status.

This research updates release identity and local-test prerequisites for the [living expanded campaign](../../docs/tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md). It does not add inference results. Model loads, coding correctness, memory peaks, latency and editor integration remain untested unless a later run record explicitly supplies them.

Target: RTX3080 10 GB, 64 GB system RAM, Windows, with owner applications open. Installed RAM plus VRAM is not one available pool. Artifact sizes below are decimal GB and exclude runtime buffers, context, image projectors unless stated, and desktop use.

## Candidate disposition

18:20UTC release refresh: [Flint1.1](../../docs/model-research/2026-12-02/flint-release-refresh.md)
and its official INT4/NVFP4 checkpoints appeared in the current publisher API.
GGUF Q4_K_M, Q3XL and higher-precision variants are pinned separately. All remain
untested; the old Flint scores do not transfer. Flint Max remains an unresolved
name, not proof that the1.1 release is Max.

| Family | Verified change since earlier research | Next action and current limitation | Family record |
|---|---|---|---|
| Qwen4 | Hosted Qwen4-Max announcement verified; local weights not found | Retain dated availability row; do not invent a local variant | [Qwen4](../../docs/model-research/2026-12-02/qwen4.md) |
| Chariot | 10.7B MoE, 1.7B and745M launch verified | Publisher exposes tokenizers; LLM downloads/license/runtime unverified | [Chariot](../../docs/model-research/2026-12-02/chariot.md) |
| Dhir | Official 2B/5B Q4 andQ8 GGUFs exist |2B Q4 verified; isolated publisher-fork CPU build/CTest pass; first collection complete, quality/tools review pending | [Dhir](../../docs/model-research/2026-12-02/dhir.md) |
| Sarvam | Distinguish Edge, base1,30B, older105B and1711 | 30B Q4 first larger Indic candidate;1711 needs conversion/capacity review | [Sarvam](../../docs/model-research/2026-12-02/sarvam.md) |
| BharatGen | Param2 community GGUFs and Patram1.5 document VLM verified | Param2 converter review; Patram access and vision runtime prerequisites | [BharatGen](../../docs/model-research/2026-12-02/bharatgen.md) |
| Inkling | Small is594B; distinct Mini offers smaller artifacts | Small capacity study; Mini partial-offload qualification after admission | [Inkling](../../docs/model-research/2026-12-02/inkling.md) |

## Proposed priority, not a quality ranking

1. **Dhir2B Q4/Q8**, then5B Q4/Q8, gives a small instructed Indic candidate with measurable precision controls. Its publisher runtime prerequisite and16K native context are explicit.
2. **Sarvam30B Q4**,19.571 GB, is a concrete larger coding/tool candidate. Test8K/16K before longer context, actual thinking on/off, and supported KV/weight placement.
3. **Inkling2Mini IQ4_NL**,17.628 GB, is a practical additional architecture experiment. Native-preserving NVFP4 andQ8 are separate tensor recipes. It does not replace requested Small.
4. **Param2 Q4/Q6**,10.544/14.301 GB, follows conversion equivalence review. Its native context is32K; a promised128K variant is not current capability.
5. **Patram1.5** gets separate document vision qualification. **Sarvam105B-1711** and **Inkling2Small** first get reproducible capacity and runtime dispositions. The smallest verified Small GGUF is171.729 GB, so it is not a resident candidate on this rig.

These priorities estimate information gained and qualification cost. They do not infer coding intelligence from parameter count, active parameters or quantization bits. No current candidate is automatically declared Strata-compatible.

Execution adjustment2December17:03UTC: fresh admission for Dhir run c found only
4.116GiB available system commit, so the living plan now prioritizes Dhir2B Q4/Q8
at4K, a supported isolated GPU build, KV/context controls and5B qualification.
Param2 Q4 is the next smaller larger-model artifact (~10.544GB) after access and
converter review; Sarvam30 and InklingMini require their own fresh resource gates.
This is a feasibility-driven order, not a quality ranking. Sarvam1 base remains an
optional completion-only control, separate from instructed coding candidates.

18:20UTC priority addition: after the current small Dhir controls, **Flint1.1
Q4_K_M** is the next long-context Flint candidate because its advertised training
changes target the owner's tool/instruction problem. Its23.388GB artifact still
needs a fresh placement/commit admission calculation. **Param2 Q4** remains the
smaller Indic reasoning candidate after conversion qualification; it must not be
presented as a native128K alternative. These are different evaluation lanes,
not a prediction that either model is better. Dhir5B Q4 is the next small control.

## Common additions to the test matrix

- Match English, Hindi Devanagari and roman Hinglish versions of the same coding problem; preserve exact identifiers, paths, numbers and output schemas.
- Verify source reads, nested instruction routing, missing files, changed facts and evidence citations. Inline supplied text and actual tool retrieval remain separate modes.
- Test Unicode normalization, combining marks, Indic numerals, JSON escaping and placeholders with explicit expected results.
- Measure context with actual tokenized inputs and output reserve; use beginning/middle/end evidence positions. Advertised context is not demonstrated retention.
- For supported vision models, use public or synthetic bilingual forms/tables/code screenshots with known answers and ambiguous or absent facts. Score OCR, structure, grounding and abstention separately.
- Speech and translation products receive their own accuracy and timing dimensions. Image understanding, SVG/code output and native image generation are distinct.

Apply new general dimensions to later models too. Old rows default to not-tried for new metrics, never zero. Native unsupported modalities are not-applicable with a reason. Existing frozen1200-second scores remain separate from extended coding diagnostics; a bare greeting retains the600-second practical ceiling.

## Evidence and review limits

Family records contain publisher/quantizer URLs, immutable repository revisions, exact byte totals and links to immutable API metadata with expected file hashes. Expected hashes are not locally verified downloads. Original model source, conversion source and runtime identities must all be retained before execution.

Qwen4 and Chariot are availability gaps, not tested failures. BharatGen source access is gated. Dhir requires a distinct graph. Param2 and Sarvam conversions need routing/tokenizer fidelity review. Ampere has no Blackwell-native NVFP4 acceleration, but supported dequantization kernels are a separate compatibility question.

The initial research slice made no weight downloads, builds, paid API calls or
inference. Subsequent coordinator execution has now verified Dhir2B Q4, built the
pinned CPU runtime and passed the publisher tokenizer CTest. Run c collected8/8
Indic responses and stopped normally; grading and actual file-tool qualification
remain pending at this checkpoint. Earlier a/b controller failures are preserved
and are not model-quality scores. Follow the family record and living plan for
execution updates; this release verification adds no numerical quality result.
