# Qwen3.5-4B Q6: independently qualified source and control plan

**Latest native evidence,3December:** see the
[standalone measured report](../../tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md).
Q6 CPU4K cold/repeat hi completes3.406/3.438s. Actual files:6/6reads,
7/9facts,6/8correct grounded fact/citation pairs; Indic4/6strict,JSON6/8,
isolated codefix7/9. An initial common-coding attempt is rejected before loading
at2.966GiB available commit; a later fresh attempt finishes normally. Its
isolated common results are intervals72/105, TTL5/34 and merge4/8; pool reaches
the output limit and remains unscored. All three graded whole tasks fail.
All earlier "pending" descriptions below are the retained source-plan snapshot,
not a claim that these completed native collections remain unrun. Larger-context,
GPU and remaining quality/editor controls are still open; checklist incomplete.

3 December2026. **Reviewed source adopted, offline tests pass and full Q6 weights
are now independently verified on physical E:. Native load, quality and editor
results remain pending.** This is the small4B Qwen3.5 checkpoint,
not a claimed local Qwen4 release. It follows useful completion/reporting of
the current Qwen9 candidate in the
[fifty-model campaign](fifty-model-campaign.md).

Q6 offers a compact high-precision control while current Windows commit
headroom limits the larger candidates. Smaller weights do not predict better
intelligence. The question is whether4B training and this tensor recipe deliver
accurate cited repository work within the actual apps-open budget.

## Exact identity and source evidence

| Field | Value |
|---|---|
| Publisher | [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Publisher revision | `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |
| Quantizer | [unsloth/Qwen3.5-4B-GGUF](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/e87f176479d0855a907a41277aca2f8ee7a09523) |
| Quant revision | `e87f176479d0855a907a41277aca2f8ee7a09523` |
| File | `Qwen3.5-4B-Q6_K.gguf` |
| Expected full bytes |3,525,956,768 |
| Remote expected full SHA256 | `fdedd781c9ce676ab66b018ca247ff78e8a33c98098a822c1e2d5075e7718f66` |
| License | Apache2.0 |
| Initial catalog/profile | `qwen35-4b-q6` / `qwen35-4b-q6-cpu0-cpukv4k-no-repack` |

The [source-review receipt](../../../reports/2026-12-03-qwen35-4b-q6-source-review.json)
records two exact adjacent HTTP206 ranges:0–8,388,607 and
8,388,608–16,777,215, each8MiB, against total3,525,956,768bytes. The first
prefix was insufficient because tokenizer metadata exceeded8MiB; the second
resolved the source read. This was not a native loader failure or model OOM.
Only16MiB was fetched. It includes raw bytes after the header, which were not
interpreted. No full model download/hash or native execution occurred.

The assembled prefix SHA256 is
`5862b1f16794d4293b02ea72a98982da58db04458be4cf57d7a53dd2062074cf`.
Metadata ends at10,943,081; tensor data begins at10,968,224. The parsed
86,921byte header fixture has SHA256
`0106d7cc0d78176b2b729b5a69b48c207896708e23a6c585f362f1016d2f4f53`.
These metadata hashes do not verify the complete weight file.

## Actual graph: no borrowed9B dimensions

The actual GGUF has **426 tensors**, hidden2560, FFN9216,32blocks,
24Gated DeltaNet recurrent blocks and8full-attention blocks. Query heads16,
KV heads4, head dimension256; native context262144. The source-derived
426-name/shape/type inventory matches the observed metadata with no missing,
duplicate or differing tensors. Quant types are177F32,177Q6_K and72Q8_0.
Thus the Q6 recipe deliberately keeps some SSM tensors at Q8.

There is one `token_embd.weight` shaped[2560,248320], one output norm and
**no stored `output.weight`**. The publisher config declares tied embeddings;
the native graph explicitly recognizes32layers/hidden2560 as4B and falls back
to token embeddings for output. Its loader reuses the original tensor within
the same buffer context. A GPU output in a different buffer may duplicate
that497.314MiB embedding while the input embedding remains CPU-side.

The publisher config mentions one optional MTP block, but this GGUF contains
no MTP/nextn tensors or block32. No speculative/MTP route is enabled. Model
family vision capability requires a separately pinned projector and qualification;
this first model condition is text-only. Native image generation is inapplicable.

Reviewed source is llama.cpp
[`4231b23dc2c46661d01157aac5245bdcf03ce4b1`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/models/qwen35.cpp),
including tied-output allocation in
[the loader](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-model-loader.cpp),
state dimensions in
[hparams](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-hparams.cpp),
and [recurrent storage](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-memory-recurrent.cpp).
This establishes source correspondence, not numerical equivalence or tested
CPU/CUDA kernels for this exact artifact.

## Tokenizer/template conditions requiring native checks

The embedded GGUF template SHA256 is
`7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67`.
It opens thinking only for explicit booleantrue; false or undefined closes
the thinking preamble. The current pinned publisher template is different
(`a4aee8afcf2e0711942cf848899be66016f8d14a889ff9ede07bca099c28f715`),
defaults thinking when undefined and changes tool-argument handling. Preserve
the exported template and set the mode explicitly; do not silently replace it.

The actual GGUF records EOS248046 and PAD248055. Selected vocabulary literals
match the publisher at eight inspected IDs, including248046=`<|im_end|>`
and248055=`<|vision_pad|>`. The publisher tokenizer instead uses
`<|endoftext|>`248044 as padding and sets add_bos=false; the model config also
lists248044 as EOS. The tokenizer config agrees with GGUF's248046 EOS.
Preserve these disagreements. Do not auto-edit stop or padding IDs to make
sources look consistent. Eight literals do not prove complete tokenizer identity.

Before quality scoring, inspect actual `/apply-template`, `/tokenize`, request
input usage, stop handling and native tool-call decoding. No native BOS policy,
template behavior or effort capability follows from source metadata alone.
Only the initial explicitfalse mode is accepted by the prepared contract.
There is no verified high/xhigh/ultra field for this template.

## Initial CPU4K admission

The first prepared profile uses CPU0/4K/f16KV, batch32/u32, threads4,
mmap, no-prefetch runtime, no-repack, no-KV/op offload, no-host, no-warmup,
cache-RAM0/checkpoints0 and no-context-shift. Native defaults are greedyT0;
frozen request controls remain recorded. One owned engine and one slot.

Admission: **8GiB availableRAM /3.25GiB availablecommit /1024MiB freeVRAM**.
The working-set maximum4.5GiB plus reserve3.5GiB gives the RAM gate. A cap may
cause paging and cannot cap private commit. CPU0 may still initialize a CUDA
context in this runtime; no zero-VRAM claim is made.

The provisional own-commit envelope1.75GiB includes0.125GiB attention KV,
approximately0.049GiB recurrent state,0.75GiB tokenizer/metadata,0.5GiB CPU/
workspace uncertainty and0.325GiB extra allowance. Add1GiB stop floor and0.5GiB
desktop margin to obtain3.25GiB. File-backed3.284GiB weights are a distinct
physical-memory concern. Allocations can exceed this source estimate; short
native qualification and telemetry decide whether longer collection is allowed.

Preserve stop floors:2.5GiB RAM /1GiB commit /400MiB VRAM /84°C. Do not close
owner applications or lower existing profile gates. Qwen9 N01 still requires
its unchanged5.5GiB commit gate. This is a different model/profile hypothesis.

Attention KV estimates are128MiB at4K and512MiB at16K with f16. One sequence
row of recurrent state is50.25MiB: R2.25MiB and S48MiB, independently derived
from24layers and the actual4B SSM geometry. Snapshot rows, padding, workspaces
and physical residency require actual logs. Static allocation and occupied
token count are different metrics.

## Ordered checklist and control matrix

Every inference row is currently **not tried natively**. B00 source adoption is
done: fourteen graph/dispatch tests pass, alongside the312-test public suite.
Source preparation is complete only for Q6 CPU4K; future rows do not expand the
initial contract implicitly. Native load and complete artifact hashing remain
separate requirements.

| ID | Work/change | Fresh gate proposal | Required exit evidence |
|---|---|---|---|
| B00 | Done: adopt reviewed contract/catalog/profile/dispatcher and source fixtures | Engine stopped; offline validation window |14graph/dispatch tests pass; full312public suite passes33.619s; actual-profile/source pins reviewed |
| B01 | Done: exact Q6 downloaded and independently full-hash verified on physical E: | Engines stopped; initial authorization passes9.107RAM/4.035commit/5395VRAM |Full3,525,956,768bytes and expectedSHA; actual426-tensor/header/template/scalars match; private qwen4-authorization-a/authorization.json |
| B02 | Done: CPU4K cold/repeated bare hi |8RAM/3.25commit/1024VRAM |3.406/3.438s; actual128MiB attention/50.25MiB recurrent; normal owned stop/no event |
| B03 | Done: same profile file-probe and Indic | Same unchanged gate |6/6reads,7/9facts,6/8grounded pairs; Indic4/6strict,6/8JSON,7/9codefix; human translation pending |
| B04 | Collected/graded: same profile four frozen common coding tasks | Same gate; request2048out/1200s |Intervals72/105,TTL5/34,merge4/8: observed failures. Pool output-limited/unscored; first pre-load rejection preserved |
| B05 | CPU4K actual1K-input context cold/repeat/edit/omitted variants | Same gate |Actual rendered/native token counts, reuse and correct changed facts/UNKNOWN; no actual file-read credit for inline delivery |
| B06 | CPU0 context4K→16K only |8.5RAM/4commit/1024VRAM, provisional |Greet then1K/4K/8K/12K targets with unchanged fixture budgets and no context shift; measure512MiB attentionKV and state |
| B07 | Native thinkingfalse→true at matched16K | B06 after actual pressure reviewed |Extend template/CLI contract first; equal requests/budgets, separate reasoning/final timing and incomplete output |
| B08 | Q6 CPU0→GPU2 at4K |8RAM/4.5commit/2048VRAM, provisional |Expected581.428MiB selected stored spans incl GPU tied-output embedding; verify native buffers, WDDM commit, same useful answers |
| B09 | Conditional GPU2→8 at4K |8RAM/3328MiB VRAM provisional; new commit gate TBD from actualGPU2 telemetry |1120.115MiB selected tensor spans; same frozen greetings/TTL/merge; no inherited quality grade |
| B10 | Conditional GPU8→16→28 at4K |8RAM; provisional4096/5120MiB VRAM; new commit gates TBD after lower arms |1833.823/2904.384MiB spans incl tied-output duplication. Maximum28; native buffers and measured WDDM/host cost required before admission |
| B11 | Q6→Q8 at same chosen placement/context |Recalculate; Q8 adds956,446,720B |Independent header/type/template review and full file hash; same fixtures/controls; report improvements and regressions |
| B12 |16K f16→q8 KV only; then useful32K/64K/128K |New cache/source/native gates, not preapproved |Measure actual allocation, occupied tokens, prefix reuse, beginning/middle/end and changed-source accuracy; preserve CPU latency costs |
| B13 | Native supported image understanding |Separate projector/runtime/image budget |One synthetic document/UI image first; OCR/fields/evidence/abstention separate from text-code scores |
| B14 | Live VS Code after an adequate context profile qualifies |Dedicated owned workspace, endpoint/model/context verified |Greeting, instruction file chain, actual code edit, changed file, earlier marker, absent-source honesty and isolated code behavior |
| B15 | Report, table/article updates, useful finalist repeats, exact-file retirement |All checklist dispositions reviewed |Per-setting bugs/pros/cons/resources/latency, full compatibility coverage, no invented composite and exact restore pins |

These are staged controls rather than an exhaustive Cartesian product. Stop
deep tuning if quality is clearly unsuitable and record every deferred arm.
The revised GPU ladder supersedes the earlier6/30/33-layer proposal; no old
measured result or frozen profile is changed. Root independently recomputes
2/8/16/28 selected spans from the pinned426-tensor header. This runtime counts
the output as an offloaded layer:28 selects blocks5–31 plus output, while the
input embedding stays CPU. Output needs a separate497.314MiB tied embedding
copy on CUDA. These source-derived spans are not actual backend allocations
or host-commit charges. Keep CPU KV fixed; measure GPU2 private/system commit,
native buffers and whole-device memory before creating the larger contracts.
Do not automatically charge all GPU bytes as private host RAM, or subtract them
from CPU commit. Actual driver/workspace costs and desktop changes remain.

Run the full12 suite on a useful qualified placement rather than every ladder
step. Its separate16K clone must pass greeting and actual context/edit/omission
checks before live VS Code. Reuse the owned normal portable frontend with a
fresh4B configuration/workspace so the sealed9B client evidence stays intact.
Read tools may be Automatic; editing requires root inspection and the normal
Ask approval for only expected synthetic paths. Terminal execution remains
excluded. Record I01 greeting, I02 instruction chain, I03 source/tests edit and
I04 changed-file/history behavior separately, including actual request budgets.
The observed9B commit drop cannot be assigned solely to VS Code; paired-client
memory planning is an estimate, not an adopted new gate or a measured culprit.
Do not bypass a coding capability filter or repair an answer before frozen
grading. Longer accurate diagnostics must be separately labelled; retain the
original1200second comparison and600second bare-greeting limits.

The first4K serving profile may be smaller than actual Copilot request overhead.
Inspect the real serialized input before sending an editor coding task. Qualify
16K or another adequate slot first; do not advertise a4K diagnostic as satisfying
the owner's many-file requirement or spoof client context capacity.

## Precision and optional vision artifact pins

Same quant repository/revision as Q6; these files remain undownloaded and their
headers/numerical behavior unreviewed. Q4/Q5 are optional capacity controls after
a useful Q6 baseline, not mandatory downloads. Q8 is the higher-precision arm.

| File | Bytes | Expected SHA256 |
|---|---:|---|
| Qwen3.5-4B-Q4_K_M.gguf |2,740,937,888 |`00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4` |
| Qwen3.5-4B-Q5_K_M.gguf |3,143,656,608 |`8814232b85594dcd46c50e5b8b29324a7efe9e746edbe8a3d1df3d3fce7aad39` |
| Qwen3.5-4B-Q8_0.gguf |4,482,403,488 |`10cc391b403021dd11c614679d2fd92f611c3681d29e29651b717316965d61e1` |
| mmproj-F16.gguf |672,423,616 |`cd88edcf8d031894960bb0c9c5b9b7e1fea6ebee02b9f7ce925a00d12891f864` |
| mmproj-BF16.gguf |675,569,344 |`302b92d565080b9cc0281186979ae75a7429ec23d14f6f7607a035539b21f3a6` |

Metadata is from the [immutable quantizer API](https://huggingface.co/api/models/unsloth/Qwen3.5-4B-GGUF/revision/e87f176479d0855a907a41277aca2f8ee7a09523?blobs=true).
Read vision preprocessing and encoder metadata before choosing one projector;
do not download multiple interchangeable-looking files without an experiment.
No image-generation result is expected from this text-output model.

## Prepared implementation and pending validation

The independent contract is
[qwen35_4b_graph_contract.py](../../../scripts/qwen35_4b_graph_contract.py).
It accepts only Q6 CPU0/4K/f16/explicitfalse and checks426 actual tensor
names/shapes/types, tied output, exact template/tokenizer observations and
unambiguous context/placement flags. It rejects9B shapes, extra MTP/MoE,
future GPU/16K/thinking arms, inherited controls and CLI aliases/overrides.
The generic context/coding collector dispatcher receives only the exact new
model ID; frozen questions and graders are unchanged.

The14prepared tests cover actual-header acceptance, concrete shape/recipe
mutations,9B/quant substitution, tied-output/MTP errors, tokenizer/template
replacement, profile aliases, environment privacy, full-size-versus-prefix
handling, existing-family dispatch and real-slot capacity. **No test was run
as part of source preparation.** Root must run them after adoption during an
offline window and review the resulting diff before any model download/load.
Full-weight hashing and runtime manifest checks remain launcher gates.

The per-model campaign remains incomplete. Preserve the current model report
and unfinished controls before rotation; do not infer18 tested lineages until
this checkpoint actually returns a native response.
