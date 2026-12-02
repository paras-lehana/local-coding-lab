# 2 December 2026 expanded model campaign

Status: matched Dhir Q4/Q8 CPU Indic and actual-file-tool diagnostics are reported.
Q4 completed with incorrect source use; Q8 exhausted4K context without a complete
answer. The earlier commit admission rejection remains separate. GPU and controlled
context qualification remain pending. This is the live continuation of the
[Nov 10 plan](../2026-11-10-plan/2026-11-10-plan-v0.12.1.md), not a replacement for
its measurements. Update this document at each completed checkpoint.

## Objective and current decision

Find the most accurate practical local assistant for instruction-heavy repository
work on RTX3080 10GB / Ryzen5800X / 64GB Windows, with applications open. Prioritize
actual file reads, rule precedence, changed-file recovery, correct code and honest
missing-information handling. A bare greeting must finish within600seconds.
Long accurate coding may use the separately labelled extended allowance.

The owner now explicitly prefers **report, retire, download next**, including the
old reference weights when their evidence is preserved. Retaining a permanent
22GB baseline is no longer required. Keep runtime/profile/download identities and
restore instructions; do not confuse a retired artifact with completed coverage.

At the initial recovery E: had12,082,978,816bytes free; Ollama inventory was empty
and no llama/Strata engine was observed. Available RAM was about9.6GiB and GPU use
about4GiB. Those are historical snapshots, not admission for another load.

The [retirement receipt](../../../reports/2026-12-02-model-retirement.json)
now records47,605,385,760bytes freed by retiring the exact Qwen3.6 Q4, Flint Q3XL
and Gemma12 QAT files after recording their hashes and reports. E: had
59,420,078,080bytes free immediately afterward, before the new downloads.
Historical26/50GiB free-RAM assumptions remain invalid. Dhir CPU run c's actual
preflight records11.077GiB available RAM,4.271GiB available commit and5840MiB free VRAM; these
dated measurements are not a reusable admission certificate. Retiring disk files
does not create an equivalent amount of available RAM or system commit.

## Checklist: done, pending, next

| ID | Work | Status | Exit evidence / next action |
|---|---|---|---|
| D01 | Recover logs, process state, source instructions and disk | Done | Nov10 collection ended normally; later grading absent; prior dirty work preserved |
| D02 | Verify new releases, variants, licenses, quants and architecture support | First pass done; availability gates remain | Six linked family records and pinned artifacts in the [release review](../../../research/releases/2026-12-02-candidate-verification.md); Qwen4/Chariot local weights are not invented |
| D03 | Review five new article inputs including HotRod | Research done; proposed trials pending | [Article review](../../../research/reviews/2026-12-02-articles.md) and articles.md distinguish claims, corrections and local evidence |
| D04 | Code evolving metrics and model/configuration coverage ledger | Implemented; final checks pending | JSON ledger and Markdown/CSV exports; controller checks passed before collection; newest renderer checks deferred during inference |
| D05 | Grade existing Flint delivered answers; preserve incomplete router/CSV | Delivered-answer review done; coverage incomplete | Native72K TS6/6, SQL6/6, history8/8;10 passing completed coding implementations,11 completed/12 attempted; router/CSV incomplete, no full composite |
| D06 | Reconcile all historical runs into coverage table | Done for current snapshot | All80 historical IDs mapped once;154 configuration rows,75 groups,72 metrics,74 attempt snapshots and31 dimensions. Dhir harness, admission, Indic and file-tool rows remain separate; missing metrics are not zero |
| D07 | Retire completed or explicitly deferred weight artifacts | Done for three recorded files | Receipt:47,605,385,760bytes retired; reports/runtime/pins remain; unfinished tests require re-download |
| D08 | New small-model qualification and common benchmark | Dhir2B Q4 Indic and file-tool review done; common coding pending | Indic2/6 strict,code5/9,translation6/6 AI-only. File probe:5/6 required sources delivered,3/9 manually visible facts,0/8 field mappings; strict JSON/schema fail. No human/all-eight score or composite. See [measured record](../../model-research/2026-12-02/dhir-measured.md) |
| D09 | Higher quant and runtime/settings comparisons while candidate is installed | Q4/Q8 Indic and file-tool pair reported; GPU/context qualification pending | Q8 Indic contracts3/6 vs Q4 2/6, code5/9 each, strict JSON4/8 vs5/8. Q8 file tools delivered6/6 sources but exhausted4096 context after219.078s; final correctness/JSON unscored. No uniform precision win |
| D10 | Flash raw Strata / HotRod exact-path / approximation controls | Pending source/runtime audit | Separate numerical and quality effects; pinned native engine |
| D11 | Large-model/dense/Indian-model rotation and Nov10 pending coverage | Pending prior gates | Every candidate tested or specific reproducible rejection |
| D12 | Finalists: seeds, held-out coding, context occupancy and lifecycle | Pending useful candidate | Three seeds, source-aware tasks, memory data, actual integration gate |
| D13 | Per-model reports, summary, article ledger and durable handoff | Continuous | Same-session updates; no undocumented deletion or silent skipped row |

## Team and ownership

The coordinator alone owns engine launches, stops and storage mutations. Candidate
research verifies releases and artifacts. Article/evaluation review checks claims
and designs tasks. The operations agent implements the coverage tool and reviews
evidence integrity. These tasks run in parallel while inference is off. During
inference, defer builds, tests, downloads, full-file hashing and graders. There
is only one active inference engine, one request slot, and no automatic retry of
a hardware-interrupted configuration. GPU investigation remains with other agents.

## Repeatable approach for every model

1. **Research before download.** Record the official identity, exact checkpoint,
   architecture, license, text/vision/audio/image-generation support, native context,
   reasoning controls, tool template, publisher strengths and limitations. Verify
   that a claimed release actually has downloadable weights and compatible quants.
2. **Plan the candidate.** List question, baseline, changed factor, success measure,
   fixture version, byte/hash pins, effective runtime requirements and expected
   memory/disk budget. Map every proposed setting to supported flags or mark it
   unsupported. Registered hypotheses are not measured findings.
3. **Make room.** Finish reports and source reviews for the previous artifact;
   preserve its immutable identity and rerun command. Retire only recorded exact
   files. Record pending tests as deferred and needing re-download. Never delete
   raw answers, reports, runtimes, arbitrary caches or user applications for space.
4. **Fetch once and verify.** Use physical E: destinations, account for every shard,
   conversion/packing temporary and free-space margin. Verify full hashes before
   loading. Reuse an existing byte-identical artifact only after identity checks.
5. **Qualify.** Pin model/runtime/template/profile/request identities, enforce RAM,
   commit and VRAM admission, then run bare greeting, streamed response and one
   actual allowlisted file-read round. Record first useful text and full completion.
6. **Common screen.** Same intervals, TTL/LRU, async pool, deep merge and instruction
   router questions across models. Source review precedes isolated code execution.
   A transport failure is not a syntax failure. Never repair the original answer.
7. **USP tests.** Run the predeclared tests appropriate to the model and also run
   newly added general dimensions for later candidates. Hindi/code-switching,
   document OCR, vision grounding or image generation require their own capability
   and task checks. Producing SVG code or describing an image is not image generation.
8. **Tune while installed.** Test supported reasoning, output budgets, KV precision
   and placement, context, weight/expert placement, batches/threads and runtime
   optimizations. Keep requested, effective and observed controls separate. Record
   an unsupported option explicitly rather than inventing a universal xhigh mode.
9. **Full evaluation.** Qualifying settings get all public/private/coding components
   under one coherent profile. Report completion, grading and cohort separately.
   Finals get three seeds and held-out tests. Freeze fixtures before collecting.
10. **Report and decide.** Write a standalone model record with all configuration
    subrows, strengths, bugs, suitable use cases, maximum tested input, resources,
    evidence and untried tests. Update the master table and articles.md. Retire
    weights after the report checkpoint; retain a production model only by a
    documented decision, not automatically because it was once selected.

## Configuration and metric matrix

The ledger stores a model row and distinct configuration rows. Every newly added
metric defaults to **not-tried** for older rows. Zero means a measured zero only.
Unsupported modalities use **not-applicable with evidence/reason**, never zero.
Download/installed/retired states are independent of evaluation completeness.

| Axis | Initial controls | Expansion rule |
|---|---|---|
| Weight recipe | Publisher reference where admitted; Q4 and Q6/Q8 or official device quant | Match checkpoint lineage; QAT/NVFP4/GGUF recipes stay distinct |
| Runtime | Compatible pinned llama first; supported Strata/HotRod or native path | Same artifact/task when possible; disclose converter/template changes |
| Reasoning | Native mode; off where supported; bounded budget | Validate actual behavior; never assume accepted API fields work |
| KV/state | q8 GPU versus CPU; f16 reference if admitted | q4/mixed only if supported; measure accuracy and actual allocation |
| Context | 4K for small admitted models; then8K/16K/32K and64/72K/128K where supported | Actual tokenized input + output reserve + overhead must fit; Dhir native16K is not a128K candidate |
| Residency | Measured conservative weight/expert residency | One change at a time, record WDDM commit and minimum free memory |
| Execution | Microbatch/thread controls, cache cold/repeated/changed prefixes | Separate prefill, reasoning, visible output and whole task |
| Approximation | Exact routed-expert path first | Tail skip, substitute experts, lossy KV and drafts get named variants |
| Language | English baseline; Hindi Devanagari; Hinglish; bilingual code instructions | Exact numerals/identifiers/negation preservation plus human-review rubric |
| Modality | Text, image understanding/OCR, audio, image generation | Only supported inputs/outputs; separate adapter and model failures |

Do not run an enormous Cartesian product. Screen single factors, then selected
2x2 interactions for KV×context, residency×batch, draft×cache and reasoning×budget.
Every excluded combination gets a reason. Native-context advertising is not a
recall test. Source re-reading is tested independently of cache capacity.

Required results include code parse/compile and behavior, file citation precision
and successful-read coverage, stale/missing-source honesty, changed instructions,
long-context facts at beginning/middle/end, maximum actual input, load/prefill/
reasoning/final/whole-task time, model RAM/private commit, whole-device VRAM,
KV allocation and occupied tokens, tool/schema reliability, interruptions and
stop reason. Model-written tests are scored separately from implementation code.

## Candidate lanes and order

The order below responds to observed apps-open commit headroom, not a forecast of
coding intelligence. The completed Flint review and three-file retirement precede
this queue. Follow the [Dhir cards](../../model-research/2026-12-02/dhir-experiment-cards.md)
and [candidate manifest](../../../research/releases/2026-12-02-candidate-verification.md).

1. **Finish Dhir2B Q4 CPU4K.** Run c's eight Indic answers are reviewed:2/6 strict
   contracts, code5/9 isolated vectors, translation6/6 AI-review criteria only.
   The code still mishandles false/zero/empty values; neither speed nor a good
   short translation qualifies it as the coding replacement. The saved six-file
   probe now verifies native read tools:5/6 required files,3/9 manually visible
   facts,0/8 field mappings and invalid JSON after178.344s. This is an actual
   source-use failure despite successful tool delivery. Next is the common coding
   screen and separately identified context controls. Runs a/b failed controller ownership
   and listener checks; they are not model-quality failures. Collection is not a
   correctness score. If tools fail, preserve that result rather than supplying
   the file text inline and calling it the same task.
2. **Dhir2B Q8 at matched4K.** Fully hash-verified and paired Indic screen done:
   strict contracts3/6, code5/9, strict JSON4/8. Q4 is2/6,5/9,5/8 respectively.
   Q8 improves some facts and regresses other behavior; no overall winner follows.
   Its paired actual-file probe delivered6/6 sources but repeated reads filled4K:
   final4007 input+89 output=4096, with no completed answer after219.078s.
   Final facts/citations/JSON are unscored;6/6 is delivery coverage only.
   See the [standalone Dhir report](../2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md).
   Retain both only while immediate source/context/runtime controls need them.
3. **Dhir GPU route.** Six official CUDA13.5 component archives are downloaded;
   isolated sm86 compilation is paused while CPU inference runs. Qualification
   remains pending; a completed build by itself will not prove model accuracy.
   Compare CPU/GPU using the same verified artifact and prompts before tuning
   layers or assuming all advertised kernels work. Never mix old CUDA12.4 DLLs.
4. **Dhir KV/context.** Compare f16 with q8 KV at4K, then populate actual8K/16K
   contexts with output reserve. Measure allocated KV, resident memory and occupied
   tokens separately. At16K f16, Q4 requires7GiB available RAM and Q8 requires8GiB;
   both require4.5GiB available commit. These are load gates, not measured peaks.
   Keep stop floors2.5GiB RAM/1GiB commit/400MiB VRAM. A failed gate defers the run;
   it does not justify lowering floors. Dhir's native context remains16K.
5. **Dhir5B MoE Q4, thenQ8 if admitted.** Requalify its distinct graph/template;
   use the same screens and Indic/source probes. Record MoE and dense results
   separately, and do not infer RAM fit from the active parameter count alone.
6. **Optional Sarvam1 base Q4/Q8 control.** This is an8K completion-only,
   noncommercial base-model comparison. It is not an instruction assistant or a
   substitute for Sarvam's announced Edge speech/translation products. Skip the control
   if it cannot answer a useful research question without diverting the campaign.
7. **Larger admitted rotations.** Param2 Q4 (~10.544GB) first needs source-access,
   license and converter review; Sarvam30 Q4 (~19.571GB) and Inkling2Mini IQ4_NL
   (~17.628GB, plus a projector for vision) follow actual RAM/commit admission.
   These decimal artifact sizes exclude runtime/KV/desktop memory and are not fit
   guarantees. Match higher quants only while their reference remains available.
8. **Flash-Next and remaining Nov10 lanes.** Reuse the verified retained Flash Q2
   artifact only after current runtime/source/admission checks. Test raw baseline
   and exact routing before HotRod prefetch/placement/pinned-RAM changes, then
   separately label substitute-expert approximations. Never replay a quarantined
   profile unchanged. Continue dense Qwen, Gemma31/other Gemma quants, CoderNext80,
   Coder30, GLM, Flint and K2 rows from Nov10 with their original cohort limits.
9. **Availability/capacity rows remain visible.** Qwen4-Max is verified hosted,
   not a verified downloadable local Qwen4. Chariot weights/runtime remain
   unavailable or unverified. Sarvam105/1711 need conversion/capacity review.
   Inkling2Small594B's smallest verified GGUF is~171.729GB; an SSD-streaming
   experiment needs a separate full-storage/runtime plan, not a resident-fit claim.

Every requested family and quant remains in the ledger as tested, pending,
unavailable, unsupported or resource-blocked with evidence. Nothing in this order
marks all requested models tested or treats an availability rejection as bad code.

## Advertised strengths and applicability

The following are explicit test scopes, not inferred abilities or scores.
**Not tried** means an applicable proposed test has no reviewed local result.
**Blocked/unverified** preserves an artifact/runtime or capability uncertainty.
**N/A** identifies a task outside this particular published interface; it is not
a measured zero or a statement about all future models from that publisher.
Consult the linked family records for source pins and exact quant variants.

| Candidate scope | Language, code and instruction tests | Modalities and specialized tests | Reasoning/runtime controls and current state |
|---|---|---|---|
| [Qwen4-Max](../../model-research/2026-12-02/qwen4.md) | Hindi/Hinglish, code and actual source reads: not tried locally | Text/image understanding: not tried; native image/audio output N/A for the researched text-output interface | Hosted release verified; local artifacts blocked/unverified; do not invent an open Qwen4 quant or an effort flag |
| [Chariot10.7B/1.7B/745M](../../model-research/2026-12-02/chariot.md) | Indian-language/code-switch and source tasks: blocked on exact weights/template | Input/output modality support unverified; do not replace unknown with N/A | Tokenizers are not weights; per-size license, runtime, quant and reasoning controls unverified |
| [Dhir2B/5B](../../model-research/2026-12-02/dhir.md) |2B Q4/Q8 Indic and actual reads reviewed. Q4 file facts3/9 manually/reads5/6/JSON fail; Q8 reads6/6 but context-limited final unscored. Common coding and5B not tried | Native image understanding/generation and ASR/TTS N/A for text-only releases; translation applicable,6/6 meaning criteria by AI only for each2B quant | Native nothink observed; high/xhigh switch unverified.16K ceiling; CPU4K f16 allocation448MiB observed. Controlled KV/context and GPU comparisons pending |
| [Sarvam Edge](../../model-research/2026-12-02/sarvam.md),74M ASR/24M TTS/150M translation | Instructed coding/file-chat ranking N/A to these separate products | ASR: word/character error and code-switched names; TTS: intelligibility/pronunciation/latency; translation: meaning/literal preservation. All blocked on public artifacts/SDK/license | Treat each product independently; no assumed llama-server support or common LLM effort flag |
| Sarvam1 Q4/Q8 base | Completion and Indic-text preservation: not tried; instructed-chat benchmark N/A in this control | Native vision/image/audio N/A; source text/code completion is distinct from tool-agent evaluation |8K base completion, noncommercial; no supplied instruction template or verified high/xhigh control |
| Sarvam30, original105 and105-1711 | Code/tools/Hindi, source freshness and long-input anchors: not tried | Native vision/image/audio N/A for researched text-only checkpoints | Native switches, GQA versus MLA, routed experts and exact conversion lineage require qualification. Draft DSpark only after target-only baseline; original105 is not1711 |
| Sarvam-M | Older24B code/language control: not tried, lower priority | Text-only; native vision/image/audio N/A | Exact quant/template/runtime admission pending; no inherited Sarvam30 scores |
| Sarvam-Translate | Protected paths/numbers/placeholders and Hindi/English meaning: not tried; coding-chat ranking outside this translation control | Native vision/image/audio N/A to this text-translation release | Gemma-derived translation route, separate license/runtime/scorecard; do not assign arbitrary xhigh |
| Sarvam-Prism | Fixed-choice decision calibration: not tried; open-ended chat, code generation and file-tool agent tasks N/A to the published interface | Text decision interface; native vision/image/audio N/A | Published FP8 route needs about120GB GPU; blocked here, not a failed coding model |
| [BharatGen Param2](../../model-research/2026-12-02/bharatgen.md),Q4/Q6/Q8 | Hindi/Hinglish reasoning, code, read tools and null/default precision: not tried | Native vision/image/audio N/A to the text-only release | Source access/converter audit pending; verify thinking control rather than assume it. Native32K; future128K N/A to this checkpoint |
| BharatGen Patram1.5 | Bilingual documents, missing fields and units: not tried; coding measured only as a separate exploratory task | Image OCR/layout/table grounding applicable but blocked; native image generation/audio N/A | Gated weights/custom vision runtime; text-decoder-only conversion is insufficient |
| [Inkling2Mini andSmall594B](../../model-research/2026-12-02/inkling.md) | Code/source/Hindi/context tests: not tried | Vision/OCR applicable with matching projector; native image generation/audio N/A | Validate native reasoning and looped-state allocation, IQ4/NVFP4/Q8 kernels. Small resident-fit estimate rejected; SSD-backed route untried |
| Flash-Next/Strata/HotRod and remaining Nov10 candidates | Same frozen and extended source/coding tasks; historical outcomes retained separately | Use each exact checkpoint's modality evidence; no family-wide assumption | Exact experts before approximation; actual KV occupancy, placement, drafts and thinking flags remain individually scoped by the36 Nov10 rows |

SVG/HTML/code that renders an image is an ordinary code-output test, not native
image generation. A vision model's textual description of a picture is also not
image generation. Any newly demonstrated modality receives its own fixture and
metric before scoring. Unavailable models retain missing measurements, not zeros.

## Article treatment and additional tests

The HotRod author's50–70tok/s is one Linux machine and includes approximations;
measure actual input length separately from allocated context. The new Strata
120tok/s and70B/4GB articles require the same check: weight location, full RAM/SSD
requirements, runtime, prompt length, cache state, output length and correctness.
The comparison tool can help discover candidates, but its memory estimates and
published benchmark scores cannot replace local admission and this test suite.

Hindi fixtures cover instruction negation, Devanagari/ASCII numerals, exact path
and identifier preservation, JSON extraction, bilingual bug repair, missing-fact
abstention and long-message instruction retention. OCR/vision use public synthetic
images with known answers; image generation uses a separate capability check and
quality rubric. No private documents are uploaded to model-finder services.

## Storage and restart rules

Record exact resolved paths, bytes, known verified SHA/revision, dependencies,
report and raw-evidence references before deletion. A shared PLE/expert pack may
depend on a shard: delete/reuse only after checking those references. A failed or
unfinished run may be retired after documenting why; its planned tests remain
pending. A stale running record is not a process. After restart, inspect live PID
creation identity, stop receipts and resource state before dispatching the next
job. Never replay a failed queue automatically or lower memory floors to force fit.

## Progress and validation log

- 2026-12-02: recovered Nov10 handoff and current process/memory/disk state;
  three parallel reviews started; coverage implementation assigned. New candidate
  inference had not started at this initial checkpoint. The plan preceded downloads
  and storage rotation; this statement is historical, superseded below.
- 2026-12-02,16:38UTC: exact-file retirement completed; the receipt records
  47,605,385,760bytes and every hash/report. Flint delivered-answer grading and
  the147-row ledger are preserved; incomplete coverage remains open.
- 2026-12-02,17:03UTC checkpoint: Dhir2B Q4 is downloaded and fully hash-verified.
  [CPU build receipt](../../../reports/2026-12-02-dhir-cpu-build.json) pins the
  unmodified publisher fork4e70a3aa6f6f3511aff4985b4e45c1f88929651c; publisher
  tokenizer CTest passed1/1. Runs a/b ended in harness ownership/listener checks,
  not scored inference failures. Run c collected all8 Indic answers and its
  receipt records requested normal stop/no new monitored hardware event. Answers
  remain ungraded at this checkpoint; actual file-tool and common coding screens
  are pending. A short clean run is not general hardware-stability evidence.
- Document updates during collection used source/receipt reads only. No concurrent
  build, full-weight hashing, grading or test suite was launched by the research
  agent. Coordinator-owned final validation and publication remain separate.
- 2026-12-02, post-collection review: [Dhir measurement JSON](../../../reports/2026-12-02-dhir-q4-indic.json)
  records2/6 deterministic contracts,5/9 isolated code vectors and6/6 translation
  criteria by Codex AI only. Human/native-speaker translation validation and the
  all-eight accuracy total remain pending; these denominators are never combined.
  Inputs were79-190tokens, so this is no long-context proof. Q8 download and CUDA
  compilation are active preparation; actual tool reads and matched comparisons
  are still pending. Corrected the admission text above to the actual run-c
  preflight rather than the earlier coordinator-authorization resource snapshot.
- 2026-12-02, ledger review: added separate Dhir Indic configuration and harness
  a/b records; retained all80 historical references. Current coverage is150
  configurations/75 groups/70 immutable attempts/58 metrics/31 dimensions.
  Sarvam original105 modality provenance now cites the original checkpoint;
  base-completion, dedicated translation/speech and fixed-choice interfaces have
  scoped N/A cells for instructed-chat fixtures. New base-completion and choice
  calibration metrics remain untried. Lightweight schema validation/export passed;
  all70 existing attempts were preserved unchanged during the scope correction.

## Owner request

Continue the campaign; inspect the supplied Strata,70B/4GB,model-finder and594B
articles plus HotRod; verify Qwen4 quants; include Sarvam,Dhīr,Chariot,BharatGen;
plan/checklist first, code the repeatable approach and evolving metric table;
research each model's strengths, test Hindi and applicable modalities, tune,
report separately and in summary, retire weights and proceed without asking
for repeated approval. Full original wording is retained in docs/prompts.md.
