# Qwen3 trained-checkpoint and capacity controls

4DecemberIST continuation: the exact original1.7B Q6 finite16K graph, GPU29
f16KV and separately authorized CPU0 f16KV profiles are adopted after root
whole-source/header/profile review. Minimal edits route the existing context,
file and Indic collectors; coding already accepts all12frozen tasks.9prepared
controls pass0.040s and6public dense identity/placement regressions pass0.033s.
Fresh23-source consent/history review is written; actual native admission is
next. This supersedes the earlier initial2K-only queue, not its rejected runs.
No model response or observed-count increment yet. See the
[single model record](../../tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md).

**10:01UTC CPU-subset follow-up:** actual static25binary hashes/PE/manifest
pass; a separate2K/q8CPU profile and9focused mocked tests pass source review.
Fresh admission rejects1.961208GiB availablecommit against2.25required. The
[sealed CPU preflight](../../../reports/2026-12-03-qwen3-cpu-subset-preflight.json)
keeps native allocations, responses and quality null. A distinct hard384MiB
Windows Job control is being prepared; no existing profile/gate is reduced,
and no tested-identity or editor-readiness credit follows from preparation.

**09:39UTC disposition:** All three selected artifacts are now fully verified
on physicalE, with independently bound310/310/398-tensor headers/templates.
Twelve source/guard controls pass0.157s. The initial2K profiles are adopted,
but fresh0.6/1.7/Instruct admissions all reject before loading at2.135/2.403/
2.195GiB available commit versus2.875/3.125/3.5required. Native inference,
quality, long context and actual VS Code work remainunrun. The
[sealed numerical record](../../../reports/2026-12-03-qwen3-dense-admissions.json)
does not add to the18observed identities. No app closed, gate lowered, old
source rewritten or baseline reset. The initial tiny reserve correction and
larger footprint forecasts below are explicit proposals, not measured fit.

3December2026 continuation. Source/installation plan, not a model ranking.
Current campaign remains18inference-observed trained identities and0completed
expanded checklists. No candidate on this page has returned local inference yet.

The current4B hybrid Q6 has serious short-input coding defects. Its native-on
follow-up rejects before load on Windows commit. The next useful question is
whether a different trained instruction checkpoint gives concise, correct code,
then whether a same-size trained reasoning checkpoint improves it. A temporary
tiny control tests the constrained host/runtime path while larger admissions
remain unavailable. It is not a recommendation to replace intelligence with
small weights or to count extra quantizations as models.

| Order / checkpoint | Exact selected quantizer artifact | Present state / reason |
|---|---|---|
| Planned next: Qwen3-4B-Instruct-2507 |[Q6_K](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/a06e946bb6b655725eafa393f4a9745d460374c9),3,306,261,600B,SHA256`cd7b21b38b3e71400587c184b6a9b04d3beb4d13fdae6464d4075dee4f1bc5ad`| Download completed09:22:34UTC; full hash verified;398-tensor graph/template/profile contract reviewed and12three-model offline tests pass; native admission rejected |
| Later trained pair: Qwen3-4B-Thinking-2507 |[Q6_K](https://huggingface.co/unsloth/Qwen3-4B-Thinking-2507-GGUF/tree/f40adb104d4d44aee52f398b60597c5866a973a3),3,306,261,632B,SHA256`1e849aece19183640fb2a0401e14e28cab540e67f28d495879b04ad5a94a2b16`| Remote metadata verified; not downloaded or native-tested |
| Temporary constrained-host control: Qwen3-0.6B |[Q8_0](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/tree/50968a4468ef4233ed78cd7c3de230dd1d61a56b),639,447,744B,SHA256`e150ed544dfe6016930c026a93913a5e3184181ebfe6ab2223ae01dd0491784c`| Download completed09:24:52UTC, full hash verified; actual header310tensors. Native qualification unrun |
| Next small coding control: Qwen3-1.7B |[Q6_K](https://huggingface.co/unsloth/Qwen3-1.7B-GGUF/tree/d7f544eead698dbd1f15126ef60b45a1e1933222),1,417,755,200B,SHA256`6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a`| Downloaded09:30:58UTC/full hash verified;310-tensor header reviewed; fresh admission rejected before native |

Publisher source pins do not establish which exact training-source revision the
quantizer used. Remote LFS hashes become local verification only after complete
file hashing. All installs use physical E; no new HuggingFace cache/dependency.

## Architecture, mode and context distinctions

The pinned [Instruct2507 config](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/cdbee75f17c01a7cc42f958dc650907174af0554/config.json)
has36layers,hidden2560,FFN9728,32query/8KVheads,head128 and262144positions.
Its actual downloaded GGUF agrees on these geometry fields; the embedded
generation suffix is the assistant prefix without an appended thinking block.
The complete398tensor/type/header contract is reviewed; native checks remain
pending after the fresh commit-capacity rejection. Its
[publisher card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/cdbee75f17c01a7cc42f958dc650907174af0554/README.md)
describes non-thinking-only operation. The
[Thinking2507 card](https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md)
describes a separately trained thinking-only checkpoint. Treating the pair as a
boolean toggle would misidentify the experiment. A small initial output budget
cannot qualify the publisher's much larger reasoning allowance.

The exact [0.6B config](https://huggingface.co/Qwen/Qwen3-0.6B/raw/c1899de289a04d12100db370d81485cdf75e47ca/config.json)
and [1.7B config](https://huggingface.co/Qwen/Qwen3-1.7B/raw/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/config.json)
both have28layers,16query/8KVheads,head128 and40960positions. Their cards
advertise32768; tokenizer model_max_length131072 is a separate metadata value,
not qualified128K support. Hidden/FFN differ:1024/3072 versus2048/6144. Both
are switchable originalQwen3 checkpoints. Vision-like tokenizer symbols do not
establish image input or native image generation.

Both tiny models have identical KV head geometry despite different weight size.
Source-derived CPU capacities at2K are224MiB f16 or119MiB q8_0; at4K they are
448/238MiB. The4B2507 dense model needs576/306MiB at4K. These are allocation
estimates, not measured resident pages or occupied KV bytes. Never copy the
Qwen3.5 hybrid's128MiB+50.25MiB state arithmetic to these dense models.

## Admission and finite execution sequence

1. Verify full artifact, then exact scalar/tokenizer/tensor/template metadata
   against the pinned qwen3.cpp loader. Output embedding ties need actual
   correspondence; an architecture name alone is insufficient.
2. Seal reviewed source/profile/runtime/artifact identities. Retain the existing
   event baseline and one-engine ownership checks. No source-only pass counts
   as a native qualification.
3. Source-plan0.6BQ8 atCPU0/2K/q8CPU KV,no-repack/no-prefetch,t4/b16/u16,
   thinkingOFF. Use conservative **new** commit admission2.875GiB, RAM4.25GiB,
   WS1.75/reserve2.5GiB; stops remain RAM2.5GiB/commit1GiB/VRAM400MiB/84C.
   The earlier2.25GiB estimate used an unqualified0.6GiB runtime forecast and
   is not adopted. The larger forecast allows the measured4B residual analogy
   plus uncertainty; it is still not a proven bound. A2.255GiB snapshot cannot
   authorize this candidate. No old model gate is changed.
   The initial reserve2.25/RAM4 proposal is also superseded before any adoption:
   the existing shared guard requires RAM reserve at least the2.5GiB stop floor.
4. Qualify actual props, generation prefix, rendered/tokenized input, cold/
   repeated bare greeting, exact buffers and sampled private/resident/system
   counters. Record normal/resource/event stops and preserve every failed arm.
5. Only with a separately admitted4Kprofile run the unchanged file/Indic/common
   code fixtures with full input/output reserve. A2Kprofile cannot reserve
   the frozen2048output plus prompt; do not shorten the fixture to fake a pass.
6. Perform actual live VS Code source/read/edit/freshness work in the owned
   synthetic workspace. API health and pure GUI-harness tests do not count.
7. Compare one useful native-thinking/publisher-sampling arm separately from
   frozenT0controls. Measure cache reuse/edit/omission and logical retention;
   no trained high/ultra effort follows from a generic budget parameter.
8. Publish each model's exact settings, observed bugs, timings, memory and honest
   checklist gaps, then decide optional precision/GPU/context controls. Keep
   unavailable tests pending and retain unfinished weights. No approval loop.

Qwen3-4B2507 tentativeCPU4K q8/f16 gates remain3.5/3.75GiB commit respectively,
pending full header/source review and current native measurements. The smaller
control does not relax these or the already rejected Qwen3.5 gates. A fresh
admission, not a historical snapshot, determines whether any model may load.
