# BharatGen: Param2 coding and Patram document vision

Verified 2 December 2026. This is a **research record, not an inference report**. No new load, latency, coding score, memory peak or editor result is claimed. Follow the [living campaign plan](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) for admission, fixtures, execution and retirement.

## Distinct candidates

Param2-17B-A2.4B-Thinking is an Apache-2.0 MoE with 32,768-token native context. A longer 128K variant is described as future work, not this checkpoint. Its custom architecture is `param2moe`. Patram1.5-7B is a separate 7.8B document VLM combining Olmo3-7B and SigLIP2, also 32K and Apache 2.0. It reads images and produces text, including structured document extraction and abstention; it does not generate images. [Param2 publisher](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking), [Patram publisher](https://huggingface.co/bharatgenai/Patram1.5-7B).

Both publisher model pages require an access grant. Public metadata was available, while unauthenticated raw configuration/card fetches returned HTTP 401. Access is a prerequisite to reviewing the original executable model code, not a model-quality defect.

## Artifact pins

Repository: [bharatgenai/Param2-17B-A2.4B-Thinking](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking/tree/a49618234cc317129db8c77778973d3b2bb0d6d1). Revision: `a49618234cc317129db8c77778973d3b2bb0d6d1`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Original BF16 shard set | 4 | 34,302,758,832 | 34.303 |

[Immutable API file metadata](https://huggingface.co/api/models/bharatgenai/Param2-17B-A2.4B-Thinking/revision/a49618234cc317129db8c77778973d3b2bb0d6d1?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [bharatgenai/Patram1.5-7B](https://huggingface.co/bharatgenai/Patram1.5-7B/tree/02bef1fe7f87ee19288aacca852a7314567e3d96). Revision: `02bef1fe7f87ee19288aacca852a7314567e3d96`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Original BF16 shard set | 3 | 15,521,657,680 | 15.522 |

[Immutable API file metadata](https://huggingface.co/api/models/bharatgenai/Patram1.5-7B/revision/02bef1fe7f87ee19288aacca852a7314567e3d96?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [militresearch/Param2-17B-A2.4B-Thinking-GGUF](https://huggingface.co/militresearch/Param2-17B-A2.4B-Thinking-GGUF/tree/1b4d31a3ce95ac98b4ce2abddefffee4df667dc6). Revision: `1b4d31a3ce95ac98b4ce2abddefffee4df667dc6`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Param2-17B-A2.4B-Thinking-Q4_K_M.gguf | 1 | 10,543,617,344 | 10.544 |

[Immutable API file metadata](https://huggingface.co/api/models/militresearch/Param2-17B-A2.4B-Thinking-GGUF/revision/1b4d31a3ce95ac98b4ce2abddefffee4df667dc6?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

Repository: [arunmcops/Param2-17B-A2.4B-Thinking-GGUF](https://huggingface.co/arunmcops/Param2-17B-A2.4B-Thinking-GGUF/tree/2245b8460a7956d2153815b7495880a804c1ae5a). Revision: `2245b8460a7956d2153815b7495880a804c1ae5a`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Q4_K_M | 1 | 10,543,617,408 | 10.544 |
| Q6_K | 1 | 14,301,287,808 | 14.301 |
| Q8_0 | 1 | 18,517,906,816 | 18.518 |

[Immutable API file metadata](https://huggingface.co/api/models/arunmcops/Param2-17B-A2.4B-Thinking-GGUF/revision/2245b8460a7956d2153815b7495880a804c1ae5a?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

The two Q4 files differ in size and identity; do not treat them as interchangeable byte copies.

## Runtime review before load

The Param2 converter maps `param2moe` to `bailingmoe2`, using conversion commit `db1165480c214ae0634bb6ad8a6ddc3783f6022b` plus a published patch, and validation commit `b80ec40d090c71399d9eb42eed17f4575ddef97c`. Audit shared experts, routing normalization, special tokens and the tokenizer pretag. A literal architecture-name absence in upstream does not prove incompatibility when a correct mapping exists; a community mapping does not prove numerical equivalence either. [Quantizer record](https://huggingface.co/militresearch/Param2-17B-A2.4B-Thinking-GGUF).

Patram uses custom Transformers code and a publisher vLLM patch. No GGUF was verified in this review. A text decoder conversion alone would omit the required vision pipeline. Original BF16 plus vision buffers cannot be assumed to fit a 10 GB GPU.

## Planned tests

Param2: qualify Q4 at 8K, then 16K/32K; compare Q6 with identical fixtures and effective controls. Q8 is conditional on measured margins. Validate whether the exported template actually honors the thinking switch before scoring an effort comparison. Apply common code, source-read, missing-fact, Hindi and Hinglish checks. Do not force 128K.

Patram: start one synthetic bilingual document at modest resolution, then tables and multiple pages. Score OCR characters, field values, units, row alignment, evidence location and refusal to invent absent facts. Include ambiguous and unreadable cells. Report image preprocessing, projector/encoder precision and peak memory. This is a separate modality scorecard.

| Dimension | Status |
|---|---|
| Publisher identities and metadata pins | Verified |
| Publisher source access | Gated; not obtained in this review |
| Param2 community GGUF equivalence | Unverified |
| Patram local Windows runtime | Unverified |
| Inference, code, Hindi, OCR and resource measurements | Not tried |

These candidates offer relevant Indic reasoning or document capabilities, but no local quality advantage has been demonstrated.

## 2 December 2026: Param2 conversion and runtime source audit

**Disposition: plausible source-level compatibility, not locally qualified.** The
mapped Q4 is a reasonable next bounded compatibility candidate after artifact
verification and fresh admission. No Param2 weights were downloaded or loaded
for this audit. No tokenization, logits, memory use, speed or quality was measured.
The exact publisher configuration/tokenizer files still return HTTP 401 without
access; public repository API metadata does not replace those files.

### What the primary sources establish

The official identifier is `param2moe` and the original class is
`Param2MoEForCausalLM`; `param2_moe` is not the published architecture identifier.
The public metadata for publisher revision
`a49618234cc317129db8c77778973d3b2bb0d6d1` exposes the class, custom-code mapping,
special-token strings and template. The community GGUFs instead advertise
`bailingmoe2`. A new native Transformers integration was merged on
1 December 2026 at `77ad7c4b2a792779e8f0d93dd96823047fb78dc6`, from BharatGen's
PR head `5ef845919b5d263b4bdd616d7ad9e2425123eecd`. It maps `param2moe` to
`Glm4MoeModel`/`Glm4MoeForCausalLM` and adds a Param2 configuration; it does not
prove the separate GGUF conversion numerically equivalent. [Official pinned
metadata](https://huggingface.co/api/models/bharatgenai/Param2-17B-A2.4B-Thinking/revision/a49618234cc317129db8c77778973d3b2bb0d6d1?blobs=true),
[Transformers integration](https://github.com/huggingface/transformers/pull/46395).

The native configuration defaults corroborate 21 layers (one dense, 20 MoE),
hidden width 2048, 32 query/8 KV heads, head dimension 64, dense FFN 9216,
64 routed experts/top six, two shared experts, per-expert width 2048, normalized
selected routing weights scaled by 2.5, Q/K normalization, tied embeddings and
32,768 context. Full rotary dimensions are explicit. Its default RoPE theta is
500,000, but **a library default is not the exact gated checkpoint's value**;
confirm that value and any scaling from the pinned original configuration before
claiming parity. No 128K support is established for this checkpoint. [Pinned
configuration](https://github.com/huggingface/transformers/blob/5ef845919b5d263b4bdd616d7ad9e2425123eecd/src/transformers/models/param2moe/configuration_param2moe.py).

### Why the converter needs more than an architecture rename

MILIT publishes its conversion patch, conversion commit and validation logs.
The patch was read, not executed. It subclasses `BailingMoeV2Model` and makes
the following explicit changes. These are reasons to review the artifact, not
proof that the artifact matches every source value. [Pinned converter
patch](https://huggingface.co/militresearch/Param2-17B-A2.4B-Thinking-GGUF/blob/1b4d31a3ce95ac98b4ce2abddefffee4df667dc6/scripts/patch_llama_cpp.py),
[base converter](https://github.com/ggml-org/llama.cpp/blob/db1165480c214ae0634bb6ad8a6ddc3783f6022b/conversion/bailingmoe.py).

| Area | Source observation | Required parity check |
|---|---|---|
| Rotary dimensions | Overrides the base converter's fallback half-rotary factor with Param2's full-rotary default | GGUF rotary dimension 64, with actual source theta/scaling; do not force theta or extend context to make loading succeed |
| Shared experts | Writes shared FFN width 2048 **per expert**; loader multiplies by two | Combined shared width 4096, not accidental 8192; gate/up/down shapes must agree |
| Tied output head | Exports the embedding tensor as `output.weight` when the source ties embeddings and omits `lm_head.weight` | Source tying flag and pre-quantization tensor equality; correct output dimensions and tensor presence |
| Routed experts | Base converter merges all 64 expert tensors and maps the selection-bias name | All experts retained in original order; gate/up/down shapes, bias and router preserved; no approximate substitution |
| Routing math | Current graph adds bias for top-k selection, then uses unbiased sigmoid weights, normalizes and applies the configured scale | Source and GGUF require sigmoid, normalized top six, scale 2.5, matching bias semantics; check normalization edge cases before claiming numerical identity |
| Pretokenizer | On an unrecognized tokenizer checksum the patch falls back to `qwen35` | Exact token-ID parity on a frozen multilingual/code corpus, including combining marks and special tokens; successful loading is insufficient |

The last row is a concrete fidelity risk. The patch describes the source letter
fragment as `(?:\p{L}\p{M}*)+`, while the mapped `qwen35` fragment is
`[\p{L}\p{M}]+`. These expressions are not identical for all Unicode text,
including leading/orphan combining marks. This source observation does **not**
establish a failing token sequence in this checkpoint: the full original
tokenizer, normalization, added tokens and merges still need inspection. A
decode round trip alone is weaker than token-ID equality.

### Template, thinking and tool contracts

The public API exposes identical template strings at the pinned publisher,
MILIT and arunmcops revisions: **4,288 UTF-8 bytes**, SHA256
`c146a290f2512f97f86154c9d27be7991dc08f0ced5b1f8785405e7d5480ef2e`.
This was a direct comparison of the three metadata strings, not a locally loaded
GGUF header or a runtime-rendering test. BOS/EOS strings are `<<|BOS|>>` and
`<<|EOS|>>`; verify their exact IDs and automatic insertion separately.
[MILIT API metadata](https://huggingface.co/api/models/militresearch/Param2-17B-A2.4B-Thinking-GGUF/revision/1b4d31a3ce95ac98b4ce2abddefffee4df667dc6?blobs=true),
[arunmcops API metadata](https://huggingface.co/api/models/arunmcops/Param2-17B-A2.4B-Thinking-GGUF/revision/2245b8460a7956d2153815b7495880a804c1ae5a?blobs=true).

The template has `<tools>` declarations, `<tool_call>` blocks containing JSON
`name`/`arguments`, and tool-response wrappers. That establishes a prompt
contract, not successful tools in llama-server or an editor. Its
`enable_thinking=false` branch appends an empty `<think>` block to the generation
prefix; the default/true branch does not. There is no demonstrated scalar
`reasoning_effort=ultra` control. Check server rendering and actual final-answer
completion for both branches; HTTP acceptance of a setting does not verify its
effect. Preserve reasoning and final text separately.

The quantizer's published validation is useful evidence of attempted inference,
but insufficient as a pass gate. Its short deterministic examples use 2K context;
some nominally non-thinking replies still contain reasoning tags, and several
finish in reasoning or mid-sentence. Hindi examples use inconsistent think-tag
spellings. These are observations of the published transcripts, not reproduced
local defects. No source-versus-GGUF logits, tokenizer parity, multi-turn file
tools or complete coding benchmark is published there. [Pinned validation
transcripts](https://huggingface.co/militresearch/Param2-17B-A2.4B-Thinking-GGUF/blob/1b4d31a3ce95ac98b4ce2abddefffee4df667dc6/validation_report.md).

### Compatibility of the inspected local runtime source

The local Dhir-support checkout at
`4e70a3aa6f6f3511aff4985b4e45c1f88929651c` was inspected read-only. Its
architecture registry, model dispatch, BailingMoE2 loader/graph and vocabulary
implementation recognize `bailingmoe2` and `qwen35`. The loader has fused QKV,
Q/K normalization, dense-leading blocks, shared experts and selection bias; it
requires a separate output tensor, which explains the converter's tied-head
copy. Layer count 21 receives an unknown **size label**, not a loader rejection
in the inspected switch. Its routing graph separates selection bias from
mixture weights. [Pinned loader/graph](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/models/bailingmoe2.cpp),
[routing implementation](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/llama-graph.cpp),
[tokenizer implementation](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/llama-vocab.cpp).

This supports a compatibility probe using a hash-pinned binary built from that
checkout. It is not a Param2 CPU or CUDA result; a CUDA build in progress is not
a working runtime. Other historical installed builds were not requalified for
this architecture. No Strata backend was verified for Param2 in this audit.

### Ordered gates before a scoreable comparison

1. **Pin and inspect the artifact.** Prefer MILIT Q4 for the first compatibility
   probe because its patch and logs are inspectable. Verify exactly
   10,543,617,344 bytes and full SHA256
   `e84708cc8261f600c8dd8eaadac15395457a12101220e4b3dc364977bb73604a`.
   Record the actual local GGUF header, tensor names/shapes/types, context,
   RoPE, expert parameters, token IDs, merges, pretag and template hash. Missing
   required tensors or inconsistent dimensions are a conversion rejection;
   do not rename metadata to bypass the loader.
2. **Review reference configuration and tokenization when access is available.**
   Freeze original source/config/tokenizer revisions and hashes without executing
   unreviewed remote code. Compare token IDs for English, Hindi/Hinglish,
   Devanagari digits, zero/false/null, composed/decomposed and orphan marks,
   ZWJ/ZWNJ, CRLF, JSON, code identifiers/paths, punctuation and literal special
   tokens. Check BOS/EOS insertion with and without templates. If access remains
   unavailable, a load/tokenize diagnostic may proceed after gate 1, but keep
   source parity explicitly **unverified**, not passed.
3. **Verify template/parser behavior before file scoring.** Render system/user,
   assistant history, thinking off/on and one synthetic tool round trip. Compare
   rendered bytes/token IDs with the reference template; verify runtime tool
   parsing and delivered tool-result bytes. Do not repair malformed calls or
   promote an advertised capability to a successful file read.
4. **Run a fresh guarded qualification.** Freeze a new profile and exact binary
   hashes; use one owned process, loopback experiment port, one slot and current
   RAM/commit/VRAM floors. Start at 8K with explicit placement and KV settings.
   Bare greeting retains the 600-second practical cap; model loading has a
   separate finite controller deadline. Verify a completed final answer and
   normal owned stop before moving to instruction-heavy tests. No blind layer
   count or full-GPU claim is justified by the file size.
5. **Compare behavior without claiming conversion identity.** Use the frozen
   Indic, file-tool, coding and history fixtures with preserved raw outputs,
   effective settings and reported token counts. Failure of tokenizer/template
   parity blocks attributing defects solely to the base model. Where a reviewed
   BF16 source run becomes feasible, add fixed short-prompt logit/top-token
   comparisons and multilingual loss checks. Quantization changes logits, so
   report tolerances/statistics; do not demand bit identity or invent a parity
   threshold after seeing answers.
6. **Expand only after qualification.** Test 16K then 32K within native limits.
   Count input after actual template/tools plus output reserve and safety margin;
   configured 32K does not allow 32K input plus another output budget. Repeat,
   changed-source and omitted-source variants remain distinct. Compare Q6/Q8
   with matched source/converter lineage, template, context, KV, sampling,
   deadlines and fixtures. MILIT Q4 versus arunmcops Q6 is also a converter/source
   comparison until that lineage is verified; it is not automatically a pure
   quantization experiment.

For capacity planning only, the published Q4 file is about **9.82 GiB**, leaving
no basis to promise full residency in a 10 GiB GPU alongside KV, compute buffers
and the desktop. With 21 attention layers, eight KV heads and head dimension 64,
the unpadded f16 K+V formula gives **336/672/1,344 MiB** at 8K/16K/32K cells;
q8_0's 34-byte blocks for 32 elements would give approximately
**178.5/357/714 MiB** for those same cells before padding/other buffers. These
are conditional architecture-based estimates, not allocations measured here.
CPU KV can preserve VRAM for weights, but does not extend native context or make
omitted history available. Actual allocator size, occupied tokens, resident
pages and whole-machine commit must be recorded separately.

**Recommendation:** keep Param2 Q4 queued for guarded compatibility and Indic
instruction/coding diagnostics. Do not reject it solely because the GGUF says
`bailingmoe2`; do not rank it as a faithful superior model solely because it
loads. The tokenizer fallback, exact RoPE/config pin, completed-answer behavior
and real tool round trip are the highest-value unresolved checks. Patram's
separate vision path remains untested and is not covered by this text-model audit.
