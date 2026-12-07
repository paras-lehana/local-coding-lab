# Granite4.0-H-Tiny Q4 on the RTX3080 host: bounded CPU protocol works

**7 December storage disposition.** The inactive Q4_K_M file was retired to make room for Qwen2.5-Coder-14B. The hashed measurements and pinned publisher download remain available. Coding, editor and higher-context checks stay queued. [Exact retirement](../../../reports/2026-12-07-dense14b-exact-storage-rotation.json)

**v0.13.10,4December2026; expanded experiments incomplete.**

[Stopped numeric protocol](../../../reports/2026-12-04-granite4-h-tiny-q4-hard1g-protocol.json) is sealed as
`db5493a59686db6d7d7be2e6bce605339b122fa2be6c909ed1a6bb6effbc7a0e`. A [separate context-rubric review](../../../reports/2026-12-04-granite4-h-tiny-q4-hard1g-context1k-review.json)
recovers7/7facts and4/6literal source mappings; retryLimit/enabled cite the
wrong source file. This is supplied text, not actual filesystem discovery.
Registry now records M44 as response-observed identity26 of52targets;
26targets remain unobserved and0expanded checklists are complete. The
separately budgeted CPU-only runtime completes a bare greeting and one supplied
1K-context response under an enforced1GiB native process/Job commit ceiling.
It proves a useful execution path; it does not establish coding accuracy,
actual file grounding, retained16K context, normal VSCode behavior or promotion.
M44 has two reviewed genuine responses. Registry credit is based on the
sealed protocol report, not this Markdown record or a download.

The native server was intentionally stopped by its owning Job after protocol
work, with empty Job/exited-process cleanup and no new monitored hardware event.
The outer coordinator returned0; the native owned-termination code is
0xE0000001, **not normal llama exit0**. The stopped state is
`engine-protocol-complete-intentional-owned-job-stop`,finished07:25:01.067092UTC.

## Why this candidate and what would justify keeping it

The owner wants precision/intelligence for coding, many linked `.github` and
`.claude` instructions, actual files/docs, changing code and long history. Apps
stay open. Fifty distinct trained checkpoints, useful tuning, actual normal
VSCode checks and honest per-model reports remain the campaign requirements.

Granite adds a different hybrid MoE/Mamba2 architecture and instruction/tool
protocol to the Qwen comparisons. Its own666-tensor Q4 artifact is4.23GB, while
only four layers use full attention. This makes its cache geometry worth testing
on this memory-constrained desktop; it does not imply better intelligence.
Keep it only if later identical file/source, frozen coding, longer-context and
normal-editor tests demonstrate accurate useful work. A quick hi is insufficient.

## Immutable identity and actual configuration

|Field|Exact evidence|
|---|---|
|Publisher|[ibm-granite/granite-4.0-h-tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/tree/791e0d3d28c86e106c9b6e0b4cecdee0375b6124),observed revision791e0d3d28c86e106c9b6e0b4cecdee0375b6124;Apache2.0. Exact conversion input/command remains unestablished.|
|Official GGUF|[Immutable quant revision](https://huggingface.co/ibm-granite/granite-4.0-h-tiny-GGUF/tree/240a43d5efe7bdcfa4205b0019bb95e4cc6e5315),granite-4.0-h-tiny-Q4_K_M.gguf,4230976352B,SHA5a38b08c441ae1adbafb1d2b8a7167e0d48734d83af68b268cefea1eec553dcd|
|Own header/template|HeaderSHA2f1ff2ec4b42fa6182dde84fcf7983ee0c5e0c5635dd22eabe2baebcb66a19c5;embedded templateSHA9524df67b77a7b25a2dfee898f75b316a157eb9d855b51e32aeac79d7c8a83ce|
|Graph|granitehybrid;40blocks,36Mamba2/4attention,hidden1536;64experts/top6,FFN512/shared1024;12Q/4KVheads/head128;SSMconv4/inner3072/state128/group1/rank48;NoPE source route. Tied input/output,no stored output.weight.337F32/286Q4_K/43Q6_K;exact layer-dependent quant map checked.|
|Context discrepancy|Own GGUF1048576 versus publisher131072;actual selected/observed one-slot16384. Neither metadata claim nor one1Kresponse validates those larger contexts.|
|Runtime|Same-source CPU-only subset b11838-noprefetch-cpu-v1,commit4231b23dc2c46661d01157aac5245bdcf03ce4b1;llama.dllSHA10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f;manifestc8287c5a2b3ce93697b833e387729a8e41d25f780d1e407090501af3278edf89. Actual loaded ggml-cpu-haswell.dll/server observed,not merely inferred from CPU0.|
|Private exact policy|private-granite4-h-tiny-q4-cpu16k-hard1g-v1,aliasgranite4-h-tiny-q4-hard1g-lab;both queried process and whole-Job caps1073741824B. Separate optional2GiB policy remains unrun and is not an automatic fallback.|
|Native placement|device none,GPU layers0,CPU f16K/V,no-kv-offload/no-op-offload/no-host,mmap/no-prefetch/no-repack/no-warmup;cacheRAM0/checkpoints0,fitoff,no context shift. All model work is CPU; spareVRAM is not used by this diagnostic.|
|Sampling/concurrency|T0,p1,k0,minp0,seed73,repeat penalty1;threads4/threads-batch4,mask0x5554/strict1;batch16/ubatch16,one slot,loopback8081;per-request cache_prompt:false. Empty template kwargs;no Qwen thinking/reasoning/effort flags.|
|Budgets|NEW finite600s whole native Job;readiness<=180s,hi max64/phase<=120s,one nominal1K cold max1024/phase<=300s,each limited by remaining Job/phase time. This is neither full context ladder nor frozen1200 coding cohort.|
|Guards|LoadRAM9GiB/commit3.25GiB/freeGPU2048MiB;WS5.5GiB actual Set/Get readback flags6,original creation identity before/after;reserve3.5. StopsRAM2.5/commit1/freeGPU400/GPU84C. One engine,original+recent event ranges;owner apps untouched.|

The fresh gate is a distinct allocation-bound policy:1GiB enforced native Job
+1GiB existing stop+.5desktop+.5guard/HTTP+.25outside uncertainty=3.25GiB.
It does not weaken an unbounded CUDA/CPU profile. The old optional8.5GiB
unbounded worksheet deliberately overcharged file size; it was not measured
private memory. Current initial/final engine and empty Ollama inventories are
separately retained. Source review binds25current public dependencies,own
private3-file policy,own frozen graph/header,Job helper/native validations and
four context-fixture inputs.27offline controls pass0.252s before native;these
are guard/source tests,not model quality.

## Observed protocol, timing and memory

|Stopped hard1g case|Input/output|SSE wall /first content|Controller|Native prefill /decode|Native decode|
|---|---:|---:|---:|---:|---:|
|Bare hi|31/10|1.453s /.875s|3.782s|.825178s /.588837s|15.2844tok/s|
|Nominal1K supplied cold|1039/142|36.375s /20.437s|38.579s|20.380855s /15.934315s|8.84883tok/s|

Both have nonempty tool-free final output and finishstop,cached_tokens0. Native
tokenize/detokenize exact roundtrip and actual input usage calibrate for both.
Granite's own professional/accurate/safe default system,role markers,message
end markers and bare assistant suffix match the native rendering. No Qwen
closed-think suffix is borrowed. Trained thinking/effort fields remainnull;
no high/ultra switch is established. The separate frozen-rubric review
reports7/7facts and4/6source mappings. The protocol receipt stays ungraded.

HTTP-readiness-after-worker-start is3.031s;whole HTTP work77.750s;native Job
including owned cleanup80.672s. Those are different timing boundaries from full
artifact verification or a cold working-set population. Native1K phase time
36.315170s is not the36.375s SSE wall or38.579s controller time. Serialized SSE
deadlines are114.532s and277.204s after probes/fitting consume phase budget.
Parsed SSE JSON events can bind reassembly/finish/usage;they do not preserve a
raw[DONE] sentinel,so no such wire-marker proof is claimed.

|Memory/resource observation|Observed /interpretation|
|---|---|
|Final pre-load availableRAM/commit/freeVRAM|12.004337GiB /3.797218GiB /6227MiB;GPU48.41C|
|Sampled process WS peak /private peak|4.016426GiB /.344463GiB across35whole-native samples|
|Job-accounted peak process /whole Job commit|369872896B /371044352B;both below1GiB,distinct from sampled private/WS|
|Whole-native system minima|FreeRAM8.150425GiB;availablecommit3.082626GiB;freeVRAM6165MiB;maximumGPU48.47C. Includes unrelated desktop activity.|
|Literal native buffer capacities|CPU_Mapped model4031.55MiB;CPU attentionKV128.00MiB;CPU recurrent55.37MiB;CPU compute3.53MiB;CPU output.38MiB. Rounded log values,not unique physical allocations.|
|Exact source capacities|CPU f16attention134217728B;one F32 recurrent row58060800B. No measured physical KV occupancy/growth.|
|Cleanup|Owned Job empty/native process exited;no cleanup/hardware error,new monitored eventfalse;intentional owner exit0xE0000001|

The central learning is the counter distinction: a4.23GB mapped artifact can
produce about4GiB working set while native private commitment stays much lower.
The1GiB Job cap bounds committed native allocations;it does not cap file-backed
physical pages,Python/HTTP workers or total RAM. It cannot authorize a larger
workload silently. The rise in sampled WS is not proven KV-cache growth;model
pages,tokenizer/workspaces and caches overlap the observation. Fixed16K buffers
plus processed tokens do not mean persistent cross-chat memory. Both requests
explicitly disable prompt reuse,and real editor/history behavior is untested.

## Current nine-item checklist and disposition

|Required item|Status|Honest remaining work|
|---|---|---|
|1Identity/provenance|incomplete|Own verified artifact/header/runtime/source/native protocol recorded;exact converter input and portable public launcher/source adoption still pending.|
|2Short-request qualification|incomplete|Cold hi complete under explicit bounded policy;repeat greeting nottried. Intentional owned stop recorded,not normal native exit.|
|3Instructions/actual files|not-tried|No AGENTS/.github/.claude tool-source delivery,precedence,absence-grounding,inventory or changed-file recovery test. Supplied inline1Ktext is not a file-read pass.|
|4Executable coding|not-tried|No frozen12attempts,syntax/isolated behavioral checks or held-out coding evidence. No suitable-task or bug-free conclusion.|
|5Context/memory|incomplete|One1Kcold1039input complete;repeat/edit/omitted/12K nottried. Configured16K/source1M not retention proof;physical cache growthnull.|
|6Precision/useful tuning|not-tried|Only thisQ4/f16CPU/direct1GiB policy observed. Higher quant/GPU placement/q8KV/checkpoints and separate2GiB policy require useful matched followups and fresh review;no exhaustive blind grid.|
|7Advertised strengths|not-tried /unsupported modalities|Tool/document protocols and supported code-completion strengths need own native/deterministic checks. Hindi/Hinglish exploratory,not advertised language proof. Selected model is text-only;native vision/audio/image generation unsupported.|
|8Live normalVSCode|not-tried|No dedicated normal selected-model I01/I02/I03P/source/code/edit/freshness result. Private API engine proof does not satisfy it.|
|9Decision/reproducibility|incomplete|Protocol evidence/report preparation done;public protocol/context seal and identity record done; matrix append/portable source,broader results and final retirement record pending. Weights retained,not retired.|

**Expanded checklist complete:false. Full-ladder/coding/composite:null.** Report
disposition readiness does not complete the experiments. The private parent is
not a production/normal-launcher profile;there is no production availability
claim or automatic startup. Its exact source/CLI/evidence are retained privately
until root reviews any portable publication. Existing working models/endpoints
are not replaced by this short diagnostic.

## Provisional take and finite next work

Observed strengths: actual CPU-only execution, own native protocol and a complete
1K response are practical with apps open despite low available commitment. The
separate Job bound makes that claim narrower and testable. Four-attention-layer
cache geometry and Mamba state merit longer-context study.

Limits: no coding/file/IDE quality evidence;no cache replay/history test;CPU
prefill dominates first content on1K;the hard1GiB limit could fail a different
request. A same-source CPU subset may avoid CUDA startup commitment,but this is
not a matched causal CPU-versus-CUDA comparison. SpareVRAM is deliberately unused
in this first reference,not evidence a GPU arm cannot help. No promotion yet.

After this report/seal,root should complete cold/repeat/changed/omitted context,
actual six-file grounding and small TTL/JS screens before spending on higher
quants. Then frozen12/Indic/normalVSCode in reviewed budgets;only conditional
matched placement/KV/checkpoint/precision arms with a measured rationale.
Never reuse the1GiB short diagnostic authority for a long coding/editor job.

Private evidence root: `local-data/2026-12-03-autonomous/`:
`granite-m44-hard1g-hi1k-root-ad-a` (raw stopped evidence),
`granite-m44-private-job-root-ad-a` (adopted private source/policy),
`granite-m44-q4-integration-prepared-v1` (frozen own graph/header integration),
`granite-m44-first-report-prepared-v1` (this report/export proposal).
Root-reviewed public numeric report:
`reports/2026-12-04-granite4-h-tiny-q4-hard1g-protocol.json`, sealed as
`db5493a59686db6d7d7be2e6bce605339b122fa2be6c909ed1a6bb6effbc7a0e`.
Reproduction requires those exact reviewed private sources and fresh single-cap
authority;the ordinary public launcher does not enforce this Job bound.
