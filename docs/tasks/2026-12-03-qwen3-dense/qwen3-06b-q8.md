# Qwen3-0.6B Q8: capacity control, no inference yet

3December2026. This is a separately trained original Qwen3 checkpoint, not a
quantization of Qwen3.5-4B. It adds no inference-observed identity yet.

The model tests the smallest practical source-qualified dense path while the
owner keeps applications open. It is a runtime/capacity control, not the proposed
intelligence winner. Q8 avoids adding a very-low-bit weight confound to that
first question. No local answer, coding bug or model-quality claim is available.

| Item | Verified artifact or proposed condition |
|---|---|
| Publisher |[Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca), Apache2 |
| Quantizer |[unsloth pinned revision](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/tree/50968a4468ef4233ed78cd7c3de230dd1d61a56b) |
| Artifact |Qwen3-0.6B-Q8_0.gguf;639,447,744B; SHA256`e150ed544dfe6016930c026a93913a5e3184181ebfe6ab2223ae01dd0491784c` |
| Local verification |Physical E, full expected file hash verified09:24:52UTC; actual310-tensor tied header, Q8weights/F32norms reviewed |
| Graph |28dense attention layers,hidden1024/FFN3072,16query/8KVheads,head128; source context metadata40960 |
| Initial profile |[CPU2K q8KV OFF/no-repack](../../../profiles/qwen3-0.6b-q8-cpu0-cpukv2k-off-no-repack.json), SHA78f98c5a... |
| Proposed execution |CPU0,mmap/no-prefetch/no-repack,t4/b16/u16,CPUq8K/V,one2Kslot,thinkingfalse/off; WS1.75GiB/reserve2.5GiB |
| Runtime |Existing isolatedb11838-noprefetch-v1, source4231b23dc2c46661d01157aac5245bdcf03ce4b1; no new build |
| Required admission |AvailableRAM4.25GiB/commit2.875GiB/freeVRAM1024MiB; unchanged live stops2.5GiB/1GiB/400MiB/84C |
| Actual admission |09:38:32UTC rejects before load: RAM9.739819GiB,commit2.134514GiB,freeVRAM5507MiB |

The [sealed admission record](../../../reports/2026-12-03-qwen3-dense-admissions.json)
keeps artifact verification separate from this failed fresh admission. No native
model allocation or OOM occurs. Ollama has no loaded models; no other inference
engine is observed at the check. Memory forecasts remain unqualified. The earlier
reserve2.25GiB proposal is corrected before adoption because it violated the
existing RAM-stop invariant; neither known gates nor live stops are lowered.

Template/publisher-supported advantages are small weights, tools/think switch and a
same-family comparison with1.7B. Limitations are unmeasured coding/file accuracy,
unqualified cache/kernel behavior, and the same KV geometry as1.7B despite much
smaller weights.2Kq8 KV is estimated119MiB, not an observed allocation. The exact
embedded template differs from the current publisher's template; its bytes are
bound independently. Tokenizer metadata does not qualify128K or vision.

| Checklist | Status |
|---|---|
| Artifact/header/source contract |Done;12offline three-model contract tests pass, not native quality tests |
| Native load/greetings |Capacity-rejected; no answer/tok/s |
| Instructions and actual files |Not tried |
| Coding/syntax/behavior |Not tried; no score |
| Context growth/reuse/edit/omission |Not tried |
| Thinking/precision/GPU tuning |Not tried |
| Hindi, advertised strengths, supported modalities |Not tried; no vision/projector qualified; no native image generation claim |
| Live VS Code normal coding |Not tried; separate source/edit/freshness workflow required |
| Report/retirement |Initial disposition recorded; expanded checklist false, weights retained |

Continue the [finite family plan](../../model-research/2026-12-03/qwen3-next-controls.md)
when the exact fresh gate admits.2K greetings do not qualify2048-output frozen
coding or long-context work; those need later separately admitted profiles.

## Separate same-source CPU-only runtime control

The installed CPU-only subset retains the exact4231b23 source and10331e86
llama.dll but excludes CUDA and other accelerator backend libraries and uses a minimal native child
environment. Root's actual static check09:56:29UTC passes all25binary hashes,
normal/delay PE closure and the exactc8287c5a... manifest. This does not qualify
native execution. The private parent requires actual owned PID/parent/FILETIME,
listener and loaded-module proofs at readiness and after each greeting.

The [separate CPU2K profile](../../../profiles/qwen3-0.6b-q8-cpu-subset-cpukv2k-off-no-repack.json)
adds device none and a new2.25GiB commit forecast derived from a prior CPU-only
no-repack measurement plus cache, uncertainty, stop and desktop margins. The
original CUDA2.875GiB gate remains unchanged. Nine focused mocked controls pass
0.123s and354public tests pass31.001s after adoption.

Actual admission10:01:17UTC rejects before weights/native at9.265903GiB RAM,
**1.961208GiB commit**,5467MiB freeVRAM and48.5C. No engine or loaded Ollama
model is observed. See the [sealed preflight report](../../../reports/2026-12-03-qwen3-cpu-subset-preflight.json).
All native timings, model scores and added tested identities remain null/zero;
this is a separately recorded resource rejection, not an OOM or a memory-saving
measurement. The separate hard-commit-bounded diagnostic's admission is also
rejected as recorded below; native execution and live VS Code remain pending.

## Hard384 diagnostic: source reviewed, admission rejected

A separate private-only Windows Job controller requires384MiB process and
whole-job commit ceilings before resuming its owned native child. Its proposed
1.875GiB load gate is0.375GiB cap plus the unchanged1GiB running stop and0.5GiB
desktop allowance. This policy is deliberately absent from public profiles:
the ordinary launcher does not enforce that Job cap. Earlier2.25/2.875GiB
conditions remain unchanged. Resident/mapped pages and the frontend are not
bounded by this private-commit ceiling.

Root's13tests pass0.128s, then source review finds stale final module proof
could be accepted after a transient read failure. Immutable v2 fixes that before
execution;15tests pass0.107s. Original-handle identity, current CPU module proof,
token calibration, exact limits/peaks and owned cleanup are required. The finite
cohort is one64-token hi,120s request inside480s native allowance; successful
cleanup would use an intentional owned Job stop, not normal llama exit0.

Actual admission10:16:41UTC rejects at8.851727GiB availableRAM,
**1.736881GiB availablecommit**,5476MiB freeVRAM and48.41C. Neither version starts
a native child or re-verifies the full weights in this failed admission.
The [sealed hard384 preflight](../../../reports/2026-12-03-qwen3-hard384-preflight.json)
retains all native timings, allocation, quality and editor results as null.
Only a fresh changed-capacity admission can execute this prepared condition.
