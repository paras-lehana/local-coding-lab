# Muse Glimmer 1.5 30B · first candidate for long, instruction-heavy tasks

**Verdict so far** — first for testing, unranked for generated code. Qwen4 Q4_K_M retains the saved-edit lead. The Glimmer articles suggest fewer output tokens on difficult tasks. The [matched Qwen experiment](2026-12-28-qwen4-paired.md) shows why we must also measure time per correct solution.

## Artifact and admission

Use [Meta INT4 Q4_K](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa) for text on Ampere. The published file is 15,686,273,440 bytes, 14.61 GiB. The separate [ggml-org Q4_K_M](https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa) uses 19,246,235,712 bytes. The Blackwell NVFP4 article used a different device. No model here fits wholly in 10 GiB at these precisions. [Candidate fingerprints](2026-12-28-candidate-pins.json) · [Meta deployment notes](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md)

Inspected the embedded GGUF with a 32 MiB range. Its tensor data starts at 13,124,000 bytes. The initial 12 MiB range was too short. The [CPU build b13735](https://github.com/ggml-org/llama.cpp/releases/tag/b13735) matched its pinned ZIP, version and help. The installed loader is stock. [Windows prefetch](https://github.com/ggml-org/llama.cpp/blob/fd36a77cf9f29abaabf0ab43dbd0667110077e15/src/llama-mmap.cpp#L775-L791) can touch mapped weights even with a working-set limit. For this build require 21 GiB available physical RAM at entry, allowing 14.61 GiB mapped data, 5 GiB floor and about 1.4 GiB overhead. Preserve the 12 GiB commit entry and 8 GiB commit floor. A build verified to avoid eager prefetch can be evaluated separately.

### Verified acquisition and first memory check

At 02:30 IST on 28 December all 234 ranges completed on E. The full file passed SHA-256 `ded20b3bb3e98b9872a53e6e4c59b4b2e4c77d793c9559ac5c534d415addeb91`. At 02:31 the controller independently checked the embedded template, size and architecture and retained the previous 28 hardware stop records. The first sample had 9.89 of 63.91 GiB physical RAM available, 7.58 GiB Windows commit headroom and 6,527 of 10,240 MiB VRAM free. It did not launch inference. C also briefly reached zero free bytes, independently of the E drive download.

A single controller started at 02:19 IST, with a six-hour window including transfer. It checks capacity every minute until about **08:19 IST on 28 December**. If admitted it verifies the full digest again and tries only the two server renderings and one short greeting. Success requires an exact reply, clean process closure and a clean event history comparison. A timeout or no admission leaves quality unscored. No login task, coding loop or editor change. At resume check the latest admission and Job receipts before counting any outcome or starting another engine.

## How much history can fit?

Found 13 full and 39 local layers, a 2,048-token local window, two KV heads per layer and 128 values per head for K and V. A simple F16 KV estimate, assuming perfect sliding-window allocation, is

```text
bytes = (13 × context + 39 × min(context, 2048)) × 2 heads × 128 × 2 sides × 2 bytes
```

That is 182 MiB at 8K, 910 MiB at 64K, 1,742 MiB at 128K and about 13.08 GiB at 1,048,576. A runtime storing all layers at full length instead would use 3.25 GiB at 64K. Measure actual buffer logs, occupancy, process and device residency separately. Quantized blocks include scales. Meta's separate cache implementation and memory figures cannot be assumed for this build.

## What was tested

The [measurements](2026-12-28-tool-schema-cost.json) retain prompt hashes and counts only. The Jinja rendering uses a sandbox, a fixed date, and transparent generation markers. We counted already-rendered input via llama-tokenize with intact tokenizer fields from a zero-tensor GGUF, parsing special tokens with automatic BOS disabled. This compares the templates and tools, without measuring a live server or actual attention. Both earlier and current revisions survived retained history. Fresh packets contained the current revision only.

Direct rendering rejected string-valued arguments in all seven archived tool histories. Decoding only the argument JSON into objects made all seven render. [llama.cpp b13735](https://github.com/ggml-org/llama.cpp/blob/fd36a77cf9f29abaabf0ab43dbd0667110077e15/common/chat.cpp#L1558-L1559) has conditional object conversion. Verify its template detection through the real server before changing any client. Do not rewrite source file contents.

| Offline input | Tokens | Interpretation |
|---|---:|---|
| Greeting / active fresh / retained | 159 / 1,919 / 2,509 | History adds 590 tokens on this fixture. |
| Withdrawn fresh / retained | 1,807 / 2,285 | Old and current instructions coexist in retained history. |
| Six-file final with tools / schemas removed | 2,372 / 1,862 | No new answer yet. |
| Copilot 52 tools / read and edit / read only / none | 38,207 / 22,831 / 22,358 / 21,710 | Keeping read and replace saves 15,376 tokens (40.24%). |
| Continue two tools / read only / none | 2,119 / 1,732 / 1,179 | Different transcript from Copilot. No cross-client speed claim. |

The Copilot request plus its 16,384-token allowance totals 54,591 or 39,215 with two tools. Both exceed 32K. Keep **64K as a test size**, then measure the actual 128K case. This read-only history used only read_file. Retaining replace_string_in_file preserves a possible editing route. Test a real save before enabling a reduced set. Research and build tasks may require more tools.

### Is the saving specific to one remote window?

Screened 114 captures and matched 96 distinct request hashes to eight [recorded editor windows](2026-12-18-undo-recovery.json), 12 requests each. The other 18 were excluded. The previous Qwen4 set of 110 pairs used a different selection. These are repeated turns in the same tasks. The 52-tool sample above is **remote** Copilot. All calculations use Muse high, unchanged message history after argument decoding and the original client reply allowance. The two-tool versions retain the respective editor's read and replace definitions.

| Archived client | Tools originally | Reply allowance | Original input range | Read and replace range | Tokens saved per request | 32K fit, original → reduced |
|---|---:|---:|---:|---:|---:|---:|
| SSH A | 52 | 16,384 | 36,175–38,207 | 20,799–22,831 | 15,376 | 0/24 → 0/24 |
| SSH B | 49 | 16,384 | 28,625–30,684 | 14,351–16,410 | 14,274 | 0/24 → 23/24 |
| Local Copilot | 4 | 8,192 | 14,107–16,426 | 13,190–15,509 | 917 | 24/24 → 24/24 |
| Continue | 2 | 8,192 | 1,361–2,119 | 1,361–2,119 | 0 | 24/24 → 24/24 |

The 49-tool high end still misses 32,768 by 26 tokens. All 96 fit the 65,536 budget, even with full schemas. Counting inputs across captures, two tools saved 36.82% and raised arithmetic 32K coverage from 48/96 to 71/96. One SSH B window closed independently below the RAM floor. Excluding it leaves 84 clean inputs, a 34.37% reduction and 48/84 → 60/84 at 32K. The [counts and hashes](2026-12-28-tool-schema-cost.json) preserve both scopes. The latter is the primary comparison. No timing or closure credit is assigned to the interrupted session.

**Decision for the editors** — keep 64K as the first realistic remote budget. Test the two-tool setting on SSH before reducing local capabilities. The local four-tool list costs only 917 extra tokens on these requests. Test 128K separately for workflows with more files, longer tool results or chat history. A budget check does not show whether the model remembers the correct rules or whether a network stream stays connected.

## Native follow-up

The [llama.cpp chat-library proof](2026-12-28-native-chat-preflight.md) accepted all seven archived histories with serialized arguments. The runtime handled the conversion that the stand-alone Jinja test needed explicitly. The remote Copilot input remained 38,207 tokens with 52 tools and 22,831 with read and replace. The synthetic ATEM parser test passed at all three chunk sizes. Treat live generation and actual editor actions as separate pending checks.

The [apps-open experiments](2026-12-28-apps-open-capacity.md) then measured an exact GPU greeting with eight placed layers and Q8 host KV up to 128K with four GPU layers. Large-context readiness still needs a real retained-history run.

## Execution checklist

- [x] Verify header, template and native tokenizer. Inspect effort with the default, off, low, medium, high, xhigh and ultra. Low/medium/high/xhigh map to 8/32/256/512. These are strength markers. The template defaults to xhigh and rejects off/ultra.
- [x] Download all weights, verify full file SHA-256 and check first available RAM and commit.
- [x] Run the one-time guarded CPU check after full SHA, launch admission and clean ownership. Verify health, alias, rendered low and high markers, archived read history and an exact short reply. Use 8K, F16 CPU K/V, 4 threads, batch 256/64, one slot, no draft or projector. The controlled b13735 build returned exact READY in 410.11 s after native high and low rendering checks. The original stock start stayed on capacity hold.
- [ ] Follow the [tuning grid](2026-12-28-tuning-grid.json) and [plan](../docs/tasks/2026-12-28-local-models/2026-12-28-muse-and-strata-v0.13.16.md). Start with greedy matched requests, then separate recommended sampling at temperature 1, top-p .95, top-k 64. Compare real source retrieval, correct refusal, predicted tokens, verified saves, tests and time at high and xhigh. Add one native tool at a time. Recheck parser reliability with ATEM. Measure F16 then Q8 cache, GPU placement, then draft depths with identical input. Check [DFlash-2 issue 36051](https://github.com/ggml-org/llama.cpp/issues/36051) before enabling CUDA drafting.
- [ ] Verify the optional projector with small screenshots and Hindi labels. The model accepts images and outputs text. Leave image generation inapplicable. Test actual local and SSH editor requests before promotion.
