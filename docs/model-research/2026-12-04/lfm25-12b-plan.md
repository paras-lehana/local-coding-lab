# M46 LFM2.5-1.2B: next small hybrid architecture control

**First native attempt, 4 December:** the CPU-only 16K model loads, but the
run stops before generation because the native rendered prompt has no textual
leading BOS marker while the proposed check expected one. The actual request
is retained; this is a protocol-check mismatch, not a measured coding failure
or a response-observed identity. The owned Job is empty, the native process has
exited, cleanup reports no errors and no new monitored event is recorded.
The source/authority/run remain preserved. A corrected protocol needs its own
source review and actual token calibration before another attempt.

The native log reports CPU mapped weights 915.96 MiB, attention KV 192 MiB,
short-convolution state 0.16 MiB and compute 2.63 MiB. These are buffer capacities,
not physical KV growth. The private 1 GiB commit cap and 2.5 GiB working-set cap
are different controls. Failure of the successful-protocol stop assertion does
not erase the actual clean stop with reason `http-qualification-failed`.

4December2026. Planned, not inference-tested. This follows M27's reviewed
finite rejection and exact-weight rotation; it does not mark M27's expanded
checklist complete. M44 Granite and original Qwen3-0.6B now have new stopped
protocol/context observations awaiting their complete reviewed reports.

The owner's priority remains accurate instruction-heavy coding, real file
references and long history. This small model is a capacity-first architecture
contrast, not the proposed intelligence winner or a speed-only recommendation.
Phi4-mini is the stronger coding-focused hypothesis among the next three;
its larger artifact and independent memory budget are still pending. Testing
another family is useful after several Qwen models recalled supplied facts
while inventing file reads or failing executable code contracts.

|Identity|Pinned source|
|---|---|
|Roster|M46, currently unobserved; no identity credit for download|
|Publisher|LiquidAI/LFM2.5-1.2B-Instruct @ `b9d816ab510f9a28dca37cb182e9da8b0226e13c`|
|GGUF|LiquidAI/LFM2.5-1.2B-Instruct-GGUF @ `8ed288026e23958ad9dfa92d53ed773a8eee7125`|
|Weight|`LFM2.5-1.2B-Instruct-Q6_K.gguf`,962843456B|
|Expected full SHA256|`c5e895c191a066f6b26a8f09f10e94cdb799e579216f87df61a7e27beacd9a2b`|
|Precision|Q6 baseline; conversion-input provenance remains a separate question|

1. Capture immutable publisher card, config, tokenizer/template and quant LFS
   pointer before downloading. Confirm license, language scope and advertised
   strengths. Never infer native vision/image generation from another LFM model.
2. Keep the existing12GiB disk reserve and one-engine/no-download-during-inference
   rules. Root retired only M27's exact811843840B weight after its report review;
   verify current free space again. Download/hash only this one artifact on E:.
3. Read its actual GGUF tensors, layer schedule, tokenizer and Jinja. The retained
   engine has an `lfm2` graph and an LFM2.5 plain-tool parser, but source presence
   is not native compatibility or working tool calls. Convolution state and
   attention KV require separate own-geometry budgets.
4. Independently budget a short CPU-only or GPU condition after that review.
   Preserve all existing gates/stops, apps, event histories and owned cleanup.
   Start with native greeting/token calibration and a counted1K context probe;
   a refused load stays unscored and adds no tested identity.
5. Collect actual tool/file-source returns and frozen coding questions. Review
   generated source before unchanged isolated grading. Keep format, fact,
   citation, incomplete and infrastructure outcomes separate. Then test the
   frozen Hindi/identifier/absence controls, matched context edits/reuse and
   supported advertised strengths. Larger context needs actual input/output
   reserves; no inference from a configured capacity.
6. Use the dedicated normal VS Code workspace for actual source read, coding
   edit and changed-file reread after its own capacity/selection checks. API
   success cannot pass this item. Record a concrete refusal if it cannot run.
7. Update the standalone model report, all nine checklist areas, comparison,
   articles, evolving configuration ledger and current plan before exact-file
   retirement. Conditional precision/placement/KV changes need a useful question;
   unrun controls stay pending, never silently complete.

Primary sources: [publisher](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c),
[GGUF](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/tree/8ed288026e23958ad9dfa92d53ed773a8eee7125).
The roster pins were captured3December. The first4December browser read failed;
no new claim is attributed to an unread card. Bounded primary-byte capture and
root review remain prerequisites for the artifact trial.

## Primary-byte review before downloading

The subsequent bounded capture succeeds for all six immutable primary files.
Root reads the complete1224-byte config,132-byte generation config,5487-byte
Jinja and the card's model/strength/language/template/tool sections. The card
SHA is `b685a20de8241fc8de6a2562e57134697f0cd2b524cc2868570c6a3a1f6c43f6`;
the config SHA is `15d6157fb6df3f8272e2fe90e18f57727ccf02a125c94469198b0f3281510185`.

- The publisher recommends this checkpoint for agents, extraction and RAG,
  and explicitly advises against programming and knowledge-heavy use. Treat
  coding as a measured limitation/control; this is not a candidate promoted
  for the owner's intelligence-first coding requirement. Phi4-mini remains
  the next stronger coding hypothesis after its own space/admission review.
- The card advertises32768 context; config says128000. Neither proves local
  reliable retention. Actual GGUF/native bounds must be checked; start small.
- Six attention blocks and ten convolution blocks are declared, hidden2048,
  query32/KV8, cache length3, tied embeddings, vocabulary65536. Shortconv state
  and attention cache are different allocations, not dense-model estimates.
- Eight advertised languages exclude Hindi. Hindi/Hinglish checks are still
  useful, but exploratory. This is text-only; vision/audio siblings are distinct.
- The license is LFM1.0, not Apache. Preserve its exact license before distribution.
- Tool calls are Python-style lists between special markers. Test the engine's
  normalized calls and actual successful file returns, rather than executing
  model-produced Python. A reasoning-preservation template branch does not
  establish a trained high/ultra reasoning selector for this Instruct model.
- Publisher sampling is T0.1/top-k50/repetition1.05, separately labelled from
  the frozen deterministic coding recipe. No precision or speed guarantee.

Private primary receipt: `local-data/2026-12-03-autonomous/lfm-m46-q6-acquisition-root-ad-b/metadata-receipt.json`.
The first acquisition helper stops on a roster-key mismatch before any metadata
download; its source/output are retained. The corrected helper uses the actual
`models` key. This is a harness correction, not a model defect or quality test.
