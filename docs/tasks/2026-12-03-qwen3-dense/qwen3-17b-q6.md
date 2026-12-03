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
