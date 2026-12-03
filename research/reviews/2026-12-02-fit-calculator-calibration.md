# FND01: fit-calculator calibration against this Windows host

2 December2026. **Offline advisory audit completed; interactive UI and prediction
accuracy validation remain untested.** No model was loaded, no weights downloaded,
and no admission threshold changed for this review. This follows
[article A17](2026-12-02-articles.md) and the
[expanded campaign](../../docs/tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md).

The useful finding is a mismatch between *nominal capacity* and *current admission*.
Our nominal64GiB/10GiB computer does not provide64GiB of free memory. Even the
small Dhir Q4 configuration was correctly refused when available Windows commit
fell below its unchanged load gate. That does not prove the calculator gave a
wrong Dhir prediction: Dhir is absent from the inspected catalog.

## Inspected method and source boundary

The [publisher page](https://thinkidiot.com/tools/local-model-finder) and its
[delivered client source](https://thinkidiot.com/_next/static/chunks/9507-665e0928db95ecf4.js)
use these assumptions: RAM reserve=max(3GiB,20%); VRAM reserve=max(0.75GiB,10%).
Estimate=weight-file size+FP16 KV/recurrent state+max(0.75GiB,15% weights).
RAM and VRAM are separate pools; partial offload is excluded. The source catalog
contains76 entries, no Dhir, and three Unsloth Flash variants. These are source
observations and offline arithmetic, not browser interaction or measured loading.

We parsed the embedded JSON data without executing downloaded JavaScript. Model
catalog identity and runtime identity must match before judging prediction error.
No private instructions, prompts, host identifiers or source files were uploaded.

## Installed memory versus the dated admission snapshot

The arithmetic for entered64/10 is51.2GiB usable RAM and9GiB usable VRAM. Neither
number is a measurement of this desktop. Windows reports63.910GiB physical RAM;
the entered64 value is a nominal rounded capacity.

| Quantity | Calculator arithmetic for entered64/10 | Context-a preflight,2Dec17:56UTC | Interpretation |
|---|---:|---:|---|
| RAM budget/free RAM |51.200GiB |9.307GiB physically available | Different definitions; the assumed reserve does not represent open applications |
| VRAM budget/free VRAM |9.000GiB |5.259GiB whole-device free | Desktop allocations already occupy substantial VRAM |
| Available system commit | No separate input in inspected calculation |2.316715GiB | Below the3GiB CPU4K load gate |
| Context-a launch | No tool prediction for Dhir | Refused before engine start | Four planned context cases remain unrun; no quality score |

The [immutable context-a receipt](../../reports/2026-12-02-dhir-q4-context-capacity.json)
records the actual counters,5GiB RAM/3GiB commit/500MiB VRAM gates, zero cases and
no launcher. It supplies a concrete admission counterexample to the assumption
that "enough installed RAM" guarantees a load; it is **not** a measured
false-positive prediction by the website.

Available RAM, process working set, private commit and the system commitment
limit are different accounting quantities. Data-file mappings can be resident
without the same private-commit cost as anonymous buffers. GPU allocations on
this Windows host also showed commit charges in historical measurements;
there is no justified universal1:1 formula for every allocation. Consult the
[local allocation evidence](../../docs/memory-and-context.md#vram-allocations-also-consume-windows-commit)
and [Microsoft's commit explanation](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/introduction-to-the-page-file).

## Dhir: a hypothetical extension, not a website result

For a transparent sensitivity calculation, insert our verified Dhir weight bytes
and its ordinary GQA KV formula into the same broad estimation approach. Q4 is
1,286,077,216bytes; Q8 is2,163,767,872bytes. Dhir has28layers,8KVheads and128head
dimension, giving114,688bytes per token for f16 K+V. Its native ceiling is16K;
there is no32K/128K Dhir result here.

| Our hypothetical model/KV scenario | Weight-file GiB | KV GiB | Assumed runtime allowance GiB | Calculated total GiB |
|---|---:|---:|---:|---:|
| Q4,f16,4K |1.198 |0.438 |0.750 |2.385 |
| Q8,f16,4K |2.015 |0.438 |0.750 |3.203 |
| Q4,f16,16K |1.198 |1.750 |0.750 |3.698 |
| Q8,f16,16K |2.015 |1.750 |0.750 |4.515 |
| Q4,q8_0,16K sensitivity estimate |1.198 |0.930 |0.750 |2.877 |
| Q8,q8_0,16K sensitivity estimate |2.015 |0.930 |0.750 |3.695 |

The q8_0 rows are our additional block-format estimate, not an option or result
from this calculator. Including scale overhead, q8_0 payload is approximately
53.125% of f16:16K falls from1792MiB to952MiB, a prospective840MiB reduction.
Alignment, actual supported kernels, workspaces, prompt-cache copies and runtime
behavior still need measurement. This does not authorize lowering existing gates.

Compare that arithmetic with **different, genuinely measured quantities**:

| Actual CPU4K file probe | Available RAM/commit before load,GiB | Sampled maximum working set,GiB | Sampled maximum private commit,GiB | Logged CPU KV allocation | Outcome |
|---|---:|---:|---:|---:|---|
| [Q4 file-b](../../reports/2026-12-02-dhir-q4-file-probe.json) |13.322 /4.230 |2.499 |1.352 |448MiB | Completed, but facts3/9 manually visible; JSON fails |
| [Q8 file-a](../../reports/2026-12-02-dhir-q8-file-probe.json) |12.531 /3.842 |2.530 |0.566 |448MiB | Tool history fills4K; final incomplete/unscored |
| [Q4 context-a](../../reports/2026-12-02-dhir-q4-context-capacity.json) |9.307 /2.317 | Not measured | Not measured | Not allocated | Admission rejected |

Do not subtract the calculated totals from sampled working sets and call the
difference prediction error: the accounting boundaries differ. Likewise, Q8's
lower sampled private commit does not establish a general "Q8 uses less memory"
rule. Both successful loads allocate448MiB CPU KV before the growing sequence of
tool turns. Allocated capacity, occupied tokens and resident pages are separate.
Q8's lack of a final answer is a context/completion limitation, not evidence that
the computer could not hold the model.

## Flash: catalog estimates and our streaming route are different experiments

For the catalog's Flash entries, the reviewed source uses30,720cache bytes/token
plus117,669,888fixed-state bytes. The following are **offline reproductions of
its arithmetic**, rounded toGiB; all exceed the nominal51.2GiB host budget.

| Catalog variant,Unsloth | Listed decimalGB |4K totalGiB |32K totalGiB |64K totalGiB |128K totalGiB |
|---|---:|---:|---:|---:|---:|
| UD-IQ4_XS |93.7 |100.581 |101.402 |102.339 |104.214 |
| UD-IQ3_XXS |82.0 |88.050 |88.871 |89.808 |91.683 |
| UD-IQ1_S |72.5 |77.876 |78.696 |79.634 |81.509 |

Our [pinned artifact catalog](../../catalog/models.json) instead identifies
ISTA-DASLab GSQ-RCO Q2_0 at66,423,878,624bytes across two shards, revision
`ed59f92082b1e93c0e96d60a8b11aab089b52f09`. Historical IQ3 also uses that
GSQ-RCO lineage. Neither is the site's Unsloth three-shard recipe; equal-looking
quant names do not make artifacts byte-equivalent.

The local Strata route maps CPU experts, streams PLE from SSD, limits native
residency and retains a GPU expert cache. Its
[9Nov static32K greeting run](../../reports/2026-11-09-flash-q2-static-qualification.json)
reached4.000GiB maximum native RSS and5.243GiB dedicated process VRAM. Those
observations demonstrate a specialized capacity route, not whole-checkpoint
residency, a good coding result, or a same-artifact calculator false negative.
Disk storage, page traffic, pinned buffers, Windows commit and latency still count.

The [dynamic64K trial](../../reports/2026-11-09-flash-q2-gpu-restart.md)
observed GPU KV growth16,384→24,576→40,960cells before a GPU-driver interruption;
the subsequent shrink trial never ran. The
[10Nov static control](../../reports/2026-11-10-flash-fecs-stop.md) recorded a
separate NVIDIA event without a memory-floor breach. A calculator cannot certify
runtime correctness or hardware stability. Neither incident is proof that a
particular quant or memory estimate caused the failure.

## Practical next checks

| Question | Controlled next action | What would count as evidence |
|---|---|---|
| Does the UI agree with our source replay? | Later open the pinned tool,select Windows64/10 and exact catalog quant/context | Saved inputs/version/output; no model-quality inference from fit labels |
| Is a nominal fit admitted with apps open? | Keep fresh RAM,commit,VRAM gates independent of the finder | Actual preflight,owned load/stop and rejected attempts; do not close owner apps |
| Does q8 KV help Dhir16K? | Admit separately named f16/q8 CPU profiles; fill the same measured token ladder | Allocation logs,resident/private/system counters,final answers and preserved output reserve |
| Does RAM cache retain facts as input grows? | Cold/repeat/middle-edit/omitted-history cases,with explicit client messages | Facts/format/source mappings separately graded; allocated bytes alone cannot prove retention |
| Can partial offload/Strata admit a larger artifact? | Match exact artifact,runtime,template,cache/residency and current resource budget | Actual allocations and complete time-to-answer; keep unmatched quant/runtime cases separate |
| Can this become an empirical calculator error rate? | Build an exact matched-artifact matrix with stable workload/counters | Predictions plus admitted/rejected outcomes at comparable accounting boundaries; no error rate yet |

Use the finder for discovery. Keep model intelligence, source-use accuracy, editor
transport, physical fit, commitment fit and runtime compatibility as separate
gates. Do not add64GiB RAM and10GiB VRAM into an unconditional74GiB allocation
pool, or treat the entire GGUF file as simultaneously private resident memory.

## Provenance and reproducibility

Retrieved2December2026 from the publisher's public site. These external-source
snapshots remain ignored local research data; only analysis and hashes are public.

| Ignored snapshot under `local-data/2026-12-02-expansion/` | Bytes | SHA256 |
|---|---:|---|
| `model-finder-source.html` |136475 |`afd492e967cb8502203de3f4c320d5974db3fc86d1d2b74f1a99b40289cdb793` |
| `model-finder-9507-source.js` |199582 |`1c5d709e82d709bd264cfee9075586a97ede7ec59251b46cc1786e1690294348` |
| `model-finder-catalog-extracted.json` |95838 |`21f067071a7cdf8aff50c04a5a462baac1c278d05a6b8e5c0cbefcc2c79478ad` |
| `fit-calibration-calculations.json` |5734 |`17708b2cabcd57a0e6fd00656cf684d76ad91bc3f4d3297c597a80c6e16e8792` |

Arithmetic uses1GiB=2^30bytes and decimalGB=10^9bytes. Flash totals reproduce
the selected file sizes, recorded cache/state fields and allowance from the
inspected source; Dhir rows explicitly insert local architecture/artifact facts.
Small source reads, JSON parsing and arithmetic ran; no interactive UI test,
inference, runtime benchmark or full test suite ran for FND01.
