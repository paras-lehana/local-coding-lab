# Qwen3-4B-Instruct-2507 Q6: next instruction candidate, no inference yet

3December2026. A separately trained Qwen3 dense instruction checkpoint, distinct
from Qwen3.5-4B and from Qwen3-4B-Thinking-2507. No actual model response is
observed, so it adds no identity to the campaign's18inference-observed checkpoints.

It tests whether a concise instruction checkpoint avoids the previous model's
long reasoning/output failures while retaining accurate source use and code.
The later trained Thinking2507 comparison is planned independently. Parameter
count, Q6 and large context metadata do not establish a winner.

| Item | Verified artifact or proposed condition |
|---|---|
| Publisher |[Pinned Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554), Apache2 |
| Quantizer |[unsloth pinned revision](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/a06e946bb6b655725eafa393f4a9745d460374c9) |
| Artifact |Qwen3-4B-Instruct-2507-Q6_K.gguf;3,306,261,600B; SHA256`cd7b21b38b3e71400587c184b6a9b04d3beb4d13fdae6464d4075dee4f1bc5ad` |
| Local verification |Physical E, full file hash verified09:22:34UTC; actual398tensors,tiedembedding/output,Q6weights/F32norms |
| Graph |36dense layers,hidden2560/FFN9728,32query/8KVheads,head128; context metadata262144 |
| Initial profile |[CPU2K q8KV OFF/no-repack](../../../profiles/qwen3-4b-instruct2507-q6-cpu0-cpukv2k-off-no-repack.json), SHAe66be52a... |
| Proposed execution |CPU0,mmap/no-prefetch/no-repack,t4/b16/u16,CPUq8K/V,one2Kslot,native non-thinking; WS4.5GiB/reserve3.5GiB |
| Runtime |Existingb11838-noprefetch-v1/source4231b23dc2c46661d01157aac5245bdcf03ce4b1 |
| Required admission |AvailableRAM8GiB/commit3.5GiB/freeVRAM1024MiB; unchanged live stops2.5GiB/1GiB/400MiB/84C |
| Actual admission |09:39:45UTC rejects before load: RAM9.786549GiB,commit2.195171GiB,freeVRAM5508MiB |

The [sealed preflight record](../../../reports/2026-12-03-qwen3-dense-admissions.json)
preserves the rejection and exact artifacts/profiles. There is no native load,
OOM, timing or quality result.2K is a greeting qualification only; the earlier
4Kq8 plan is a separate unrun condition with the same conservative commit gate.

Its [publisher card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/cdbee75f17c01a7cc42f958dc650907174af0554/README.md)
describes non-thinking-only operation. The actual embedded generation template
ends at the assistant prefix and has no enable_thinking switch. Generic high/
ultra settings therefore do not create a trained reasoning mode. Advantages
remain source-supported hypotheses: concise instruction tuning, tools and high
context metadata. Limitations include unmeasured code/file reliability, dense
KV cost and insufficient current commit.4Kf16/q8 estimates576/306MiB are not
observed allocations. The source's256K capacity is not qualified retention.

| Checklist | Status |
|---|---|
| Artifact/header/source contract |Done;12offline three-model controls pass |
| Native load/greetings |Capacity-rejected; no inference |
| Files, citations, instruction precedence |Not tried |
| Executable coding and syntax |Not tried; no score |
| Context growth/reuse/edit/omission |Not tried |
| Sampling, precision, GPU and trainedThinking2507 comparison |Not tried |
| Hindi and supported modalities |Not tried; no qualified vision/projector or image generation |
| Live VS Code code/edit/freshness |Not tried |
| Report/retirement |Initial disposition recorded; expanded checklist false, weights retained |

Continue the [finite family plan](../../model-research/2026-12-03/qwen3-next-controls.md)
with fresh memory and owned-process admission. No new model is counted from
downloads, profile/catalog presence, source controls or this written report.
