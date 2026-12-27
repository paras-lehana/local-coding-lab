# 28 December 2026 · Muse, Qwen and Strata · 0.13.16

## Decision before the next download

**Can a dense 4-bit model finish the right change with fewer generated tokens?**
Qwen4 Q4_K_M stays the reference for sourced edits. Start **Meta Muse Glimmer 1.5 30B INT4 Q4_K**, text only. Its strongest case here is completing difficult multi-file work with fewer unnecessary steps. Dense layers still need bandwidth every token. The 5090 result used a drafter and a different precision. A useful score here requires the right final answer, current sources, a saved diff and passing tests. Record any missing evidence. Compare practical time only after correctness.

### Before any new inference

- [x] Recover the Dec 23 queue, compare the original requests, check task outcomes and inspect RAM, commit, disk, engines, driver and incident history. Keep the old hardware records and failed configurations.
- [x] Audit and archive the two Qwen4 arms, protect Q4, verify redownloadability, exact file hash and ownership. Recover disk only from the completed NVFP4 diagnostic. Preserve its untested cells and recovery manifest.
- [x] Inspect official Meta bytes, chat template, vocabulary, sampling and compatible Windows CPU build. Pin both artifacts. No global installer, projector, draft, background startup or editor setting changes.
- [x] Run the new offline tuning report on both existing arms. Include actual stream closure, cache hits, first final text and total wall time. Do not mistake tool markup or reasoning for answers.
- [x] Finish and verify the official Muse download. Record the first capacity decision and the controller expiry below.
- [ ] Recheck memory for every launch. Keep the apps open. Require 9 GiB available RAM, 12 GiB commit headroom, 12.5 GiB disk reserve, no competing engine, a free loopback port and the complete reviewed hardware history. Stop an owned inference below 5/8 GiB RAM/commit or on a new stopping event. Start with a bounded CPU job, mapped loading with the build-specific prefetch allowance below, one slot and a short answer. Qualify CUDA separately.

## Work order

| Priority | Experiment and purpose | Starting controls and one change at a time | What advances it |
|---|---|---|---|
| 1 | Muse 1.5 INT4 Q4_K against Qwen4 Q4_K_M. Test whether fewer tokens pay for dense execution. | 8K, four threads, CPU K/V, FA on if supported, no draft. Test the true effort tokens and visible answer limit. Compare high then xhigh on the same six-file final, active and withdrawn links. | Short greeting under 600 s, verified source bytes, correct final, no fabricated file when the rule disappears. Track whole 1,200 s tasks separately from 3,600 s diagnostics. |
| 2 | JetBrains Mellum2.1 Instruct then Thinking. Distinguish quick diffs from autonomous tool choice. | Official Q4_K_M, one slot, no MTP. Match Qwen3.5 9B where feasible. Run identical Python, TypeScript, SQL and file-dependent tool cases. Try Q6_K after Q4 functionality. | Count unnecessary or malformed calls, repeated reads, wrong paths, regression passes, refusal on a missing file and seconds to a saved fix. |
| 3 | Top pair from 1–2 and reference Qwen4. Minimize time to accepted change without dropping instruction coverage. | Repeat with tools absent, minimal, full. De-duplicate exact infrastructure repetitions only when source identity permits. Test 8K, 16K, 32K, 64K, 128K one at a time, recording real occupancy and output room. | Save actual transmitted bytes, visible finals and isolated test receipts. Preserve head, middle and tail citations, changed policy after 1/5/20 turns, Hindi filenames and zero/false values. |
| 4 | Flash-Next quality on Strata, then llama.cpp with and without expert cache. | Start from the safe plan-only settings in the [Strata guide](../../strata-config.md). IQ3_XXS quality target, Q2_0 capacity control, IQ2_XS between, IQ3_S only if admitted. | Require measured headroom and a new profile. Skip historical incident conditions. No conflation with HotRod, Tandem or pruned Coder. |
| 5 | Bonsai 2 Q2_0 stock transform-aware path, then Prism packs and Bonsai 2.5 controls. | Loader correctness, schema tax, native effort, 8K vs 32K output with equal opportunity for controls. | Separate capped, cutoff-recovered and invalid finals. Run the TTL edge cases and six-file contract before any speed decision. |

For supported finalists measure split placement versus plain layers, cache placement and type, then native draft off versus one depth per run. Change only one factor per pair. Use alternating order and at least three paired repeats before ranking time. Try a vision input only after text qualification and a compatible projector. Leave image generation inapplicable for text-output models. Record every combination as a subrow including failed launches. A second GPU is required for the tensor-parallel branch. See the [previous queue](../2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md) and [campaign](../2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) for unresolved precision, model, editor and long-code work. These tests amend the order without cancelling the backlog.

## 28 December checkpoint

| Owner item | Decision | Evidence | Next uncompleted task |
|---|---|---|---|
| Halogen, configuration script | Skip that engine on Ampere. Use the local one-factor sweep. | [Source comparison and all eight reviews](../../../articles.md) | Time every supported finalist against a matched no-draft control. |
| Muse articles 2 and 5 | Priority one. Check grounded correctness per output token and missing facts. | [INT4 template, KV estimate and synthetic cases](../../../reports/2026-12-28-muse-glimmer.md) | Admission, native parser, greeting, saved edit and tests. |
| JetBrains | Instruct and Thinking are separate checkpoints. | [Mellum](../../../reports/2026-12-28-mellum.md) | Q4 with no MTP, compare generated code and tool choice. |
| Bonsai | Retry the 2.0 stock-compatible pack under the correct loader. | [Bonsai](../../../reports/2026-12-28-bonsai2.md) | Confirm transformed layers and compare matched output allowances. |
| RAM and GPU | Use free RAM and Windows commit as separate entry conditions. | [Qwen4 runtime measurements](../../../reports/2026-12-28-qwen4-paired.md) | Compare weights, dynamic expert reuse, reads and KV placement on supported GPU builds. |
| Flash on Strata | Keep incumbent and proposed flags separate. | [Configuration and two chart transcriptions](../../strata-config.md) | Get a local release plan, then qualify a changed profile. |
| Gamechangers | Hardware prerequisite missing. One 3080 is visible. | [Pinned llama.cpp multi-device requirements](https://github.com/ggml-org/llama.cpp/blob/fd36a77cf9f29abaabf0ab43dbd0667110077e15/docs/multi-gpu.md) | On two devices, verify architecture support and compare layer, tensor/internal and tensor/NCCL on each supported finalist. Use the same model, GPU pair, F16 K/V, FA on, explicit fit off and context. Log link bandwidth, topology and build, including NCCL detection at build time. |

### Execution and stops

1. The [Qwen4 queue](../../../reports/2026-12-28-qwen4-paired.md) finished six paired scenarios. Its larger conversion failed to improve the source checks and expired on the six-file prompt. All 12 Jobs closed. Retired only that exact text file after a full hash recheck, recoverable range, single-link and no-engine checks. Preserve its pins, unrun cells, raw streams and the installed Q4 control.
2. [Header review](../../../reports/2026-12-28-candidate-pins.json) and [editor projections](../../../reports/2026-12-28-tool-schema-cost.json) are complete. Compiled a [96-row one-GPU grid](../../../reports/2026-12-28-tuning-grid.json) across five configurations. Each row is a proposed condition. Measured rows and unsupported routes have their own receipts. No new trained identity earns generation credit from an HTTP header.
3. The full official Muse file passed SHA-256 at 02:30 IST. At 02:31 the first sample had 9.89 GiB available physical RAM and 7.58 GiB commit headroom. The one-time check has until about 08:19 IST on 28 December to admit a greeting. No generated answer at this checkpoint. The stock Windows loader can prefetch, so require 21 GiB physical for this one build (file plus running floor and overhead) and 12 GiB available commit. Keep 9/12 as the existing minimum for a demonstrated prefetch-controlled path. After full verification the one-time monitor checks resources for up to six hours including transfer, then exits on expiry. It checks history, competing engines, port, CPU modules and exact alias, renders the low greeting and high active request, then attempts one 64-token greeting in a bounded Windows Job. A new stopping event ends qualification. No auto-start at login. Fresh programming and editor requests are a later stage.
4. Before timing, request the actual editor tool list, input, new and stale rules and reserved reply. On the archived Copilot read task 52 tools to read + replace saved 39.58–40.24% across four template projections. In the expanded Muse sample 84 clean captures fit 64K with reserves. A two-tool projection saves 15,376 tokens on SSH A, 14,274 on SSH B and just 917 on local Copilot. Retest source acquisition and one real save with that pair on SSH first. Keep a full tool set comparison on tasks requiring discovery, builds and test execution. Preserve at least the requested output and include tool results across turns.
5. Keep every pending historical lane. In particular, the changed-rule saved edit, true occupancy at editor length, long Qwen3.6 and Gemma 4 controls, Flint, large model fit checks, Indian-language tracks, Flash raw versus Strata, HotRod and Tandem stay open in the previous queue. One inference engine at a time. Complete scope reports and record recovery pins before rotating weights.

### 04:02 continuation

Mellum Instruct Q4_K_M passed its full binary and template checks. A capacity snapshot held the stock launch at 12.89 GiB free RAM and 12.06 GiB commit. The 7.52 GiB mapped file plus the existing 5 GiB floor and loader overhead require 14 GiB at stock admission. Return to Muse when an isolated prefetch-controlled loader has passed its small-model controls and the candidate launch can meet 9/12. The [new native chat report](../../../reports/2026-12-28-native-chat-preflight.md) gives exact cases and latest execution status. Muse returned exact READY on the controlled CPU build. First visible text took 392.42 seconds and the stream completed at 410.11 seconds. Larger working-set or CUDA placement is needed for a practical dense profile. Mellum returned exact READY in 2.157 s, then failed the latest-policy answer with the stale revision and 400 ms. Native CUDA 12.4 b13735 passed device discovery and a four-layer Qwen witness. The Thinking checkpoint download began at 04:27 IST. The next CPU replay uses the exact same source history as Instruct. For partial CUDA on Muse, start with a single change to eight layers and verify the active model buffer size. Keep the CPU F16 cache as the control, verify the current memory and event history before launch, and compare time to visible final text. Keep actual edits and retained-instruction correctness open.

### Replan with the current desktop load

- Apply the [measured capacity rules](../../../reports/2026-12-28-apps-open-capacity.md) before each run. Check physical RAM, commit and VRAM independently. Use smaller qualified placements or models on a capacity rejection.
- **Fast text check** — Muse eight GPU layers, 8K, F16 host KV, explicit low for the greeting, four threads and 3 GiB resident cap. The observed commit peak was 3.63 GiB. Keep the 4 GiB Job cap for this profile. Once it fits, try the same linked-rule replay and score correct current sources.
- **Long-context check** — Muse four GPU layers, 64K Q8 CPU KV. Verify a retained and withdrawn instruction after roughly 8K, 16K and 32K actually occupied input. Test both full and two-tool prompts against their original reply allowance. Run 128K separately after the 64K source and save checks. Two allocation probes already proved readiness.
- **Compact check** — Mellum Thinking versus Instruct, identical source history. Try a lower reasoning budget with the same total reply limit, then increase the total allowance separately only if data justifies it. Keep the stale-rule and output-limit outcomes separate.
- **Desktop** — Keep the audited Local LLM workspace exclusions. Sample private resident memory and commit independently before tuning another workspace. Patram and browser configurations stay in use. Optional background apps can be evaluated when their state permits safe closure.

### How to use the sweep

Run from the repository root with Python. These commands write JSON to standard output. They neither start an inference engine nor change installed settings. The comparison consumes sanitized paired trial records with request and closure evidence.

```powershell
python scripts/tune_local.py --plan muse
python scripts/tune_local.py --plan qwen4 --gpus 2
python scripts/tune_local.py --compare reports/2026-12-28-qwen4-paired.json
```

For each row, bind the runtime revision, model hash, hardware, exact factors, source prompt hash, client and output budget. Compare against the named parent. Keep native frontend controls distinct from projections. Collect quality under the frozen tests and log manual review separately. Record sampled RAM, commit, VRAM, resident pages, KV allocation and occupancy. Publish a separate configuration subrow including exit reason, prompt tokens, cache hits, first visible final, total generation, finished code, actual test and latest-source citation results. Timing alone cannot promote a model.

**User decision** — leave apps open, prioritize precision and long source-linked instructions, preserve the 20-minute score and label longer coding runs. No change to the production endpoint.

## Source appendix

The eight full articles stay private. The [article ledger](../../../articles.md) records the claims, corrections and actions. The [Strata guide](../../strata-config.md) preserves both charts as searchable tables and numbers.

### Owner request

> lets add new things to the plan too. i have new articles if thsoe help you
>
> first article on halogen and a script, do we need that, how is halogen comapred to strata. Also the script we can also have.
>
> second on muse model,. add to plan
>
> thiord on a new jetbrains model:
>
> foruth on bonsai, see if you learn something new and want to retry
>
> fifth again on muse glimmer, read it together the already one on glimmer,
>
> sixth very important on RAM vs GPU, se if we doing things right as we have adbundant 64 gb ram and a good gpu
>
> seventh is about the ram and strata settings, looks good too, do read and i am pasting photos of article too, as it has various settings , this all should be in a seperate strata config doc and you summarize it for me too
>
> eigth on gamechangers, do see if have tried them, do add them in the plan, it should be tried on the top candidates.
>
> now think what we need to do first apart from model,. then rearrange the model plan and start with most important model, do remember to follow the approach on documentation and trying
