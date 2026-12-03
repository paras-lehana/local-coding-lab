# Qwen3-1.7B Q6: next dense control

Prepared4December2026IST; source integration adopted, native inference pending.
It does not yet add to18observed trained identities. No production promotion.

Fresh GPU16K authorization passes12.575954GiB availableRAM/8.043247GiB available
commit/6536MiB freeVRAM after full artifact/runtime verification and both event
ranges. Actual inference is next. Final source validation:362public tests pass
29.294s;662staged hash-sensitive blobs match exact working bytes.

The preceding [Qwen3.5-4B Q6 record](../2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md)
now records fullGPU full12, native thinking controls and actual normal Continue
workflows. Its GPU speed is useful but one complete coding pass/nine failures/
two unscored answers and invalid-path loops do not satisfy repository work.
Its experimental checklist remains incomplete; weights are retained for the
unrun higher-precision/context arms. Documentation disposition is not a pass.

## Why this next control

Original Qwen3-1.7B changes the trained checkpoint and uses dense attention,
with compact Q6 weights that leave room for a meaningful16K serving baseline.
This can test tool/source behavior under a different model and a fully GPU
profile while apps stay open. It is a capacity/integration control, not a claim
that1.7B is smarter than4B. Qwen3-4B-Instruct-2507 remains the subsequent
downloaded instruction candidate; its own graph and source admission must be
qualified. Different trained checkpoints must not be represented as quant rows.

| Identity/control | Pinned value |
|---|---|
| Publisher | [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B); catalog license Apache2 |
| Quantizer | [unsloth immutable revision](https://huggingface.co/unsloth/Qwen3-1.7B-GGUF/tree/d7f544eead698dbd1f15126ef60b45a1e1933222) |
| Artifact | Qwen3-1.7B-Q6_K.gguf;1,417,755,200bytes;SHA256`6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a` |
| Runtime | b11838-noprefetch-v1;source4231b23dc2c46661d01157aac5245bdcf03ce4b1 |
| First profile | [GPU29/16K/f16](../../../profiles/qwen3-1.7b-q6-gpuall16k-f16-off-no-repack.json):28repeating blocks plus output; CPU input embedding |
| Separate fallback | [CPU0/16K/f16](../../../profiles/qwen3-1.7b-q6-cpu0-cpukv16k-f16-off-no-repack.json); explicit independent admission, never automatic |
| Shared controls |4threads,b16/u16,mmap/no-repack/no-prefetch,no warmup; nativeOFF/enable_thinkingfalse; one slot/checkpoints0/no context shift |
| Dense KV forecast |28layers×8KVheads×128×2K/V×2bytes×16384=1792MiB; no hybrid recurrent state; forecast, not native measurement |
| Admission | GPU:8GiB availableRAM/7GiB availablecommit/5120MiB freeVRAM; CPU:8.5/5.25/1024; unchanged stops2.5/1/400/84C |

Nine source/guard/dispatch controls pass0.040s before native use. Three existing
controllers gain exact-model dispatch; lifecycle, graders and the five4B graph
conditions remain unchanged. Full metadata/header/template bindings are own
1.7B, not reused hybrid geometry. A fresh23-source review and both historical/
recent hardware-event ranges are required. Admission precedes full model hash.

## Ordered execution and checklist

1. Fresh source/profile/artifact/runtime authorization and native1K context
   controls; verify actual closed-thinking template and one16K slot.
2. If that completes, separately collect12K supplied-context controls, actual
   file/precedence/absent-fact task and Hindi/literal/JSON/code diagnostic.
3. Collect all12frozen coding tasks in one run; root reads complete delivered
   code, then uses the existing isolated grader after normal engine stop.
4. Dedicated normal VS Code/Continue source routing, source-grounded code edit,
   isolated behavior and changed-file/history recovery when prerequisites pass.
5. Use measured memory/bottlenecks to select worthwhile KV/thinking/sampling
   controls, preserving first answers and nulls. No blind permutation explosion.
6. Seal sanitized numeric reports, canonical rows and comparison/pros/cons;
   review the complete checklist, record unfinished arms, then rotate exactly.

| Required item | Current status |
|---|---|
| Identity/header/source | Done source review; fresh physical artifact/runtime verification pending |
| Short/native context qualification | Not tried on this16K profile |
| Actual files/instructions/absent facts | Not tried |
| Frozen executable coding | Not tried |
| Longer actual context/KV memory | Not tried;1792MiB is forecast only |
| Precision/KV/placement/thinking | Baselines prepared; no native comparison |
| Hindi/model strengths | Not tried; native vision/image generation unsupported for selected text model |
| Normal VS Code edit/freshness/history | Not tried; own endpoint/source/qualification binding pending |
| Report/decision/retirement | Partial; no quality ranking, no retirement |

See the [source/capacity research](../../model-research/2026-12-03/qwen3-next-controls.md)
and [maintained graph contract](../../../scripts/qwen3_dense_graph_contract.py).


## Historical initial admission record

# Qwen3-1.7B Q6: small coding comparison, no inference yet

3December2026. Distinct original Qwen3 checkpoint, not a second0.6B quantization.
This source-qualified candidate adds no inference-observed identity yet.

Its purpose is a useful small coding/file-grounding comparison after the tiny
runtime control. Q6 retains more weight precision than the original3-bit large
model; this is a test rationale, not a promise of syntax or reasoning quality.
No local answer, measured advantage or model bug has been observed.

| Item | Verified artifact or proposed condition |
|---|---|
| Publisher |[Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e), Apache2 |
| Quantizer |[unsloth pinned revision](https://huggingface.co/unsloth/Qwen3-1.7B-GGUF/tree/d7f544eead698dbd1f15126ef60b45a1e1933222) |
| Artifact |Qwen3-1.7B-Q6_K.gguf;1,417,755,200B; SHA256`6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a` |
| Local verification |Physical E, full file hash verified09:30:58UTC; actual310tensors, tiedembedding/output, Q6weights/F32norms |
| Graph |28dense layers,hidden2048/FFN6144,16query/8KVheads,head128; source context metadata40960 |
| Initial profile |[CPU2K q8KV OFF/no-repack](../../../profiles/qwen3-1.7b-q6-cpu0-cpukv2k-off-no-repack.json), SHAea86c7fb... |
| Proposed execution |CPU0,mmap/no-prefetch/no-repack,t4/b16/u16,CPUq8K/V,one2Kslot,thinkingfalse/off; WS2.75GiB/reserve3.5GiB |
| Runtime |Existingb11838-noprefetch-v1/source4231b23dc2c46661d01157aac5245bdcf03ce4b1 |
| Required admission |AvailableRAM6.5GiB/commit3.125GiB/freeVRAM1024MiB; unchanged live stops2.5GiB/1GiB/400MiB/84C |
| Actual admission |09:38:57UTC rejects before load: RAM9.940758GiB,commit2.403488GiB,freeVRAM5508MiB |

The [sealed disposition](../../../reports/2026-12-03-qwen3-dense-admissions.json)
contains exact profile, receipt and header pins. No native OOM, answer, load
time or tok/s is measured. Its private-memory forecast is separately larger
than0.6B's; current available RAM or spare VRAM cannot replace Windows commit.

Source-supported reasons to compare it are more learned capacity than0.6B,
native tools/think switch and the same KV geometry. Its2Kq8 cache estimate is
still119MiB, not an observed reservation or physical occupancy. Its template
has different null-content handling from0.6B and is independently pinned.
No model-mode or precision benefit follows from the twelve passing harness
tests. Publisher32K, config40960 and tokenizer131072 remain distinct fields.

| Checklist | Status |
|---|---|
| Artifact/header/source contract |Done;12three-model offline contracts pass |
| Native load/greetings |Capacity-rejected; no inference |
| Actual files, citations and instruction precedence |Not tried |
| Coding/syntax/behavior |Not tried; scoresnull |
| Context growth/reuse/edit/omission |Not tried |
| Thinking/precision/GPU tuning |Not tried |
| Hindi and model strengths |Not tried; no qualified image capabilities |
| Live VS Code code/edit/freshness |Not tried |
| Report/retirement |Initial record made; expanded checklist false, weights retained |

Follow the [family plan](../../model-research/2026-12-03/qwen3-next-controls.md):
qualify greetings first, then separately admit enough context/output reserve
for unchanged file, coding and editor fixtures. No phase-ending approval needed.
