# RAM, VRAM, quantization and context

**17 December. Verify warm and changed-source reuse at 30,724 tokens.**
Qwen3.5 Q4 reused 30,720 tokens on exact repeat and 15,248 after the
middle edit. The fixed CPU Q4/Q4 attention arena was 108 MiB. Each
recurrent checkpoint was 19.27 MiB. The server peaked at 0.798 GiB
working set and 0.526 GiB private memory. Windows recorded 5.59 GiB
available physical RAM and 9.93 GiB available commit at their minima.
[Cold, repeat, edit and omission results](../reports/2026-12-17-qwen35-q4-30724-b16-context-ladder.md)

**17 December. Measure real CPU cache use through 30,724 input tokens.**
Qwen3.5's 32K slot kept its Q4/Q4 attention allocation at 108 MiB.
It saved 19.27 MiB recurrent checkpoints at input positions 15,248,
30,692 and 30,720. The server reached 0.796 GiB sampled working set
and 0.524 GiB sampled private memory. Windows reached 3.80 GiB available
RAM. The request finished in 1,100.67 seconds with 7/7 facts and
3/6 citations. [Paired context and RAM results](../reports/2026-12-16-qwen35-q4-30724-batch32-cold.md)

**16 December. Measure live Qwen3 cache allocation at 2K.** The same
164-token request reserved **119 MiB** with Q8_0 K/V and **224 MiB** with
F16 K/V. With the Q8_0 model weights fixed, the peak model working set
was **0.780 GiB** and **0.882 GiB** respectively. F16 improved the frozen
inventory median while every carried-stock verdict stayed at 3/18.
[Matched generation and behavior](../reports/2026-12-16-qwen3-q8-inventory-f16-kv-native.md)

**16 December 20:19 IST.** Windows counted **3,337 MiB** of available
physical memory on the 64 GiB host. **3.06 GiB** was reclaimable standby
cache and **0.20 GiB** was free or zeroed. Available commit was **6.09 GiB**
and Ollama reported zero loaded models. The sampled inference process list
was empty. Purging standby would change the composition of already
available RAM. The larger jobs require separate physical RAM and commit
checks.
[Windows counter sample](../reports/2026-12-16-available-ram-standby-sample.json)

**15 December · compare Qwen4's CPU cache precision.** At 128K, the native
planner reports **3,263.09 MiB** for F16/F16, **1,763.09 MiB** for Q8/Q8,
**1,443.09 MiB** for Q8/Q4 and **963.09 MiB** for Q4/Q4. Q8/Q4 preserves
the Q8 sparse index. The paired authored CPU graph controls recorded
larger output differences with Q4 values. [Native plans and scores](../reports/2026-12-15-qwen4-cpu-cache-precision-matrix.md)

**15 December · measure Qwen4's native CPU memory plans at 16K, 64K and 128K.**
With Q8 K and V, nominal attention KV grows from 170 to 680 to 1,360 MiB.
The sparse index grows from 42.5 to 170 to 340 MiB. Recurrent state stays
at 63.09 MiB. The opt-in single-CPU scheduler uses a 1.20 MiB arena in all
six dry batch and context combinations. Physical memory under full
inference remains to be measured. [Measurements](../reports/2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

**14 December · calibrate the occupied 64K and 128K Qwen4 inputs.**
The two full inputs occupy 49,123 and 98,332 tokens. The middle
edit can reuse at most 24,470 and 49,076 prefix tokens. The native
tokenizer needed at most 123.23 MiB of working set. A full-weight
trial still has to measure allocator capacity, page residency,
fresh prefill and the final rule answer.
[Exact packets and remaining controls](../reports/2026-12-14-qwen4-occupied-64k-128k-packet-recheck.md)

**14 December · observe storage allocation and drive headroom separately.**
Prism's idle CUDA DLL occupied **301.33 MiB**
less after lossless compression, while volume-wide free space dropped
in the same interval. Exact archived preview cleanup then restored
the model reserve. The LFM3 launch gate uses current host counters.
[Physical allocation and drive measurements](../reports/2026-12-14-hotrod-disk-reserve-recovery.md)

**13 December · line numbering adds from 623 to 1,206 input tokens.**
Six native count receipts match the local template and tokenizer exactly.
Removing tool-added line numbers alone saves **623** input tokens in
GLM, **979** in Qwen3-Coder-30B and **1,206** in the two-copy Kimi
request. Compacting blank separators as well saves **742–1,444**
tokens. Each control retains all facts and the original 8,192-token
output allowance. A matched inference run still needs to test whether
removing line labels improves record counts.
[Prompt measurements](../reports/2026-12-13-ledger-transport-token-budgets.md)

**13 December · source order and thinking mode across three tokenizers.**
The final file placement raised the matching edit prefix by **6,271**
tokens on LFM3 and **5,459** on Bolt E4B, beside Qwen4's 6,000.
Switching thinking modes on the same cold input left **12,799**
matching LFM3 tokens and **two** on Bolt. LFM3 changes an assistant
marker near the end. Bolt inserts an early system turn. The next
native comparison will warm each mode independently.
[Matched source and mode calibration](../reports/2026-12-13-source-order-cross-vocabulary.md)

**13 December · move a frequently changed source behind stable history.**
On the exact 12,267-token Qwen4 fixture, the native tokenizer found
**640**, **6,043** and **12,043** matching tokens when the one edited
file was at the beginning, middle and end respectively. Every full
request used the same token count and source bytes. The late layout
adds 6,000 candidate reuse tokens versus the middle. This is the
limit from matching tokens. The queued checkpoint run will test
actual reuse and correct answers.
[Exact source-order calibration](../reports/2026-12-13-qwen4-12267-source-order-prefix.md)

**13 December · distinguish full history from cached history at 52K.**
The server saw **51,660** tokens on Qwen3.6 Q4's first 640-record
follow-up and reused **51,565**. Gemma 4 31B received **9,779** tokens
on its first 120-record follow-up and reused **zero**, despite the full
original ledger being present. The next Gemma tool turn reused
**10,056**. Qwen3.6's 2,048 MiB expert-cache profile showed **20.38 GiB**
peak RSS and **5.27 GiB** dedicated VRAM at readiness across the native
session. The measured RAM includes the model and other buffers. The
linked KV occupancy ladder gives the separate context-residency evidence.
[Wire, cache and history evidence](../reports/2026-12-13-archived-long-history-verification.md)

**13 December ? widen disk headroom before the compact coding queue.**
Transparent NTFS compression recovered **131.87 MiB** in the free-space
counter across 38 inactive Dhir and Tandem link and object outputs. Each
file retained its bytes and identity, and a separate control verified
decompression restores the original allocation. E: rose to about
**175 MiB** above the compact coding disk threshold. The **6 GiB**
physical RAM admission remains the pending condition.
[Physical allocation and file hashes](../reports/2026-12-13-compact-queue-build-intermediate-disk-recovery.json)

**13 December · recover disk allocation from inactive link outputs.** Six
named Tandem and Dhir static libraries retained the same SHA-256 hashes and
file identities after NTFS compression. The two measured volume gains
totaled **123.6 MiB**. That space admitted both Qwen4 two-pass adapters.
After staging the depth control, E: was **38.35 MiB** above the existing
reserve. No model weights, running binaries or owner apps were changed.
[Exact file and volume receipts](../reports/2026-12-13-qwen4-recurrence-three-adapters-staged.json)

**13 December · recover disk headroom for the compact cohort.** After the
Q4 acquisition, E: had 9.34 MiB above the benchmark disk floor. NTFS
compression of 517 published Markdown and CSV pages raised that margin
to 176.06 MiB. Every file retained its exact bytes and identity. This
operation measured disk allocation and added no inference or RAM
measurements.
[Disk and queue receipt](../reports/2026-12-13-qwen35-0p8b-q4-full-match-and-disk-reserve.json)

**13 December · QAD awake cache comparison queued.** All **11** serialized tokenizer fields and all **287** tensor names and shapes match across the installed Q4, Q6 and QAD packages. The third package can use the same 89-token fixture, CPU f16 KV, 8K slot and 1.25 GiB resident ceiling. The live trial requires **5.25 GiB** available RAM. During the passive checks, Windows peaked at **3.58 GiB** available. Six verified lab waiters totaled at most **35.5 MiB** private resident or **73.2 MiB** summed working set. Closing all six would still leave the host short of admission. No processes were terminated or trimmed. The exact source and configuration findings are reflected in the Qwen3 and LFM3 roster checklists. The QAD preflight sent zero native requests. [Exact preflight and passive samples](../reports/2026-12-13-lfm3-qad-cache-preflight-and-owned-ram.json)

**13 December · same awake history gives different results with Q4 prefix reuse.** The Q4 and Q6 runs used a single 8K slot, CPU f16 KV, a 1.25 GiB resident ceiling and idle sleep disabled. Every scored request used the same 89-token render and token IDs. Q4 recovered the label in **2/2** full replays and returned `UNKNOWN` in **2/2** replays that reused 45 tokens. Q6 recovered it in **4/4**, including both with reuse. Q4 cached prefill took **0.478–0.583 s** versus **1.006–1.055 s** for full prefill. Q6 calls ended in **5.063–5.906 s**. All eight setup replies were exact `READY`. For this fixture, Q4 without reuse is a reproducible workaround. General file recall and the internal cause remain open. [Matched request, token and closure evidence](../reports/2026-12-13-lfm3-awake-prefix-cache-matched-quants.json)

**13 December · Q4 quoted-label prompt scores 3/4.** Rephrasing the opening message, quoting the label and requesting exact retention changed the warm and resent prompt from 81 to 89 tokens. The warm request reused 45 tokens and returned `UNKNOWN`. The exact same 89-token request after sleep reused zero and returned `linen-mango-cedar`. The omission control still returned `UNKNOWN`. The original Q4 wording failed both label requests. This variant changes the first message in three cases. A cache-on/off test while awake can check whether the warm/wake difference reproduces with the same 89-token input. The endpoint shut down cleanly with the same Windows stopping records. [Quoted-history receipt](../reports/2026-12-13-lfm3-q4-quoted-idle-history.json)

**13 December · matched LFM3 Q4 and Q6 idle-history test.** At the same 1.25 GiB resident ceiling, 8K single slot, f16 CPU KV and 30-second idle timer, Q6 passed **4/4** and Q4 passed **2/4**. Only the native model path and alias changed. With the same prompts, Q6 recovered the exact label both warm and after sleep. The warm request reused **37 of 81** tokens. After sleep it started with zero cached tokens and returned the label in **6.906 s**. The omitted history returned `UNKNOWN`. Q6 reproduced its four passes at 1.0 GiB. Both Jobs closed with two native sleep/wake cycles and unchanged Windows stopping records. [Matched receipts](../reports/2026-12-13-lfm3-q4-q6-matched-native-idle-history.json)

**13 December · LFM3 Q6 wakes twice and passes 4/4 exact history controls.** At 8K with f16 CPU cache and a 1.0 GiB resident ceiling, the 30-second idle timer brought sampled process RSS down to **7.32 and 7.61 MiB**. A warm request reused **37 of 81** input tokens and returned the exact label. The post-sleep request with that same history reused **0 of 81**, reconstructed it, and returned the label in **8.062 s**. The post-sleep request without the history returned `UNKNOWN` in **3.531 s**. Minimum sampled available RAM was **3.38 GiB**, the Windows stopping records were unchanged and the Job closed. The earlier Q4 run passed **2/4** at a different 1.25 GiB ceiling. Keep the equal-ceiling comparison open. [Native receipts](../reports/2026-12-13-lfm3-q6-ws1-native-idle-and-history.json)

**13 December · trim three lab waiters and queue a smaller LFM3 resident profile.** All three exact observers stayed alive. Their sampled working sets dropped by a combined **56.4 MiB**. Windows available RAM rose at most **23.8 MiB** over the next 40 seconds and ended **56.0 MiB lower**. No sample reached **5.25 GiB**. The separate **1.0 GiB** LFM3 Q6 idle/history profile retains the exact prompts, 8K context, 30-second sleep and 3 GiB stop floor. Its **5.0 GiB** startup floor retains the same 4 GiB margin. The registered **1.25 GiB** test remains open. [Exact RAM samples and next scope](../reports/2026-12-13-idle-waiter-trim-and-lfm3-ws1-preflight.json)

**12 December · measure the cost of the admission inventory.** The existing Windows check took **2.38–2.60 s** and reached **117.4–120.6 MiB** of sampled helper RSS. One full WMI sweep took **1.32–1.37 s** with a similar helper peak. An in-process shadow took **0.03–0.11 s** without launching a helper. All eight idle observations found zero inference engines and an empty Ollama model list. Seven synthetic controls covered rejection of loaded or unreadable state and occupied ports. The current scanner remains in use. Trial the lighter scan as a pre-lease check only after live process matching is verified. Whole-system fluctuations cannot attribute the earlier admission drop. [Matched resource and safety evidence](../reports/2026-12-12-windows-admission-inventory-overhead.json)

**12 December · measure the Continue restart admissions.** The portable VS Code 1.149 workbench opened its owned debugger after readings of **4.60** and **4.55 GiB**. It reached the memory guard before capturing the changed-rule request. The scoped window closed and the same native admission watcher resumed. The trial using the installed VS Code 1.150 image never launched. The 34 samples peaked at **4.35 GiB** against the **4.50 GiB** startup floor. No model requests or new quality scores were added. [Exact admissions and cleanup](../reports/2026-12-12-qwen4-continue-archive-editor-memory-admissions.json)


## Four tokenizers on the same file instructions

The original Qwen3 tool turn delivered five distinct files, seven repeated successful reads and one failed router lookup. The router request used the wrong path. I replayed the request through four installed tokenizer and chat-template pairs. The Qwen3 control matches its two recorded native prompt counts, **500** and **2,698**. An earlier renderer ignored the explicit thinking flag and was four tokens short on both.

| Model | Original five-file request | Exact duplicate reads removed | Full six numbered reads | Full six raw reads | Full six inline files |
|---|---:|---:|---:|---:|---:|
| Qwen3 0.6B Q8 | 2,698 | 1,460 | 1,613 | 1,408 | 1,003 |
| LFM3 1.7B Q4 | 2,539 | 1,361 | 1,509 | 1,343 | 1,024 |
| Bolt E4B Q4 | 2,888 | 1,496 | 1,619 | 1,400 | 1,091 |
| Qwen4 35B Q4 | 2,807 | 1,527 | 1,676 | 1,462 | 1,044 |

The duplicate control preserves the original failed lookup and all five source bodies. It removes **1,178–1,392 tokens** across the four tokenizers. Removing line numbers from the separate six-file tool control saves **166–219 tokens**. With a 1,024-token reply reserve, the inline control leaves **21 tokens** in a 2K Qwen3 slot, exactly fills the LFM3 slot, and exceeds 2K for both Bolt and Qwen4. Use 4K for the matched six-file comparison. The original and shortened token vectors share only **559–705** prefix tokens, so editing an existing history can also reduce how much of that prefix can be reused. The live run must measure actual reuse and answer quality. [Token counts and replay checks](../reports/2026-12-12-six-file-token-cost-and-repeat-control.json)


**12 December · separate cold and warm editor latency.** The first tool call spent **281.95 s** reading 1,399 uncached tokens. In the final edit turn, **1,649 of 1,746** prompt tokens were reused. Native timing shows **26.67 s** for the remaining prefill and **686.14 s** generating 914 tokens. Test generation controls on this warm edit and prefill controls on the cold read. [Historical measurements](../reports/2026-12-12-qwen4-original-continue-prefill-versus-decode.json)


**12 December · close Bolt projector and media handoff.** Transferred and full-hash verified the pinned Bolt E4B BF16 media projector. E: retained **12.80 GiB** after the transfer. Fresh admission peaked at **4.456 GiB** against **7.25 GiB**. There were **zero native media requests**. [Exact artifact and media record](../reports/2026-12-12-bolt-e4b-projector-transfer-and-media-outcome.json)


**12 December · check idle RAM and queue the next eligible profile.** Three idle samples gave **2.996 GiB** median available RAM, including **2.872 GiB** standby. The ownership screen found no lab engine or workbench to release. The quoted-label follow-up deferred at **3.082 GiB** against **5.25 GiB**, before native work. An owned observer looks for two consecutive eligible samples before handing off to Qwen4 Continue, the LFM3 Q6 comparison, or the Q4 prompt wording control. [Measured idle window and admission](../reports/2026-12-12-lab-idle-ram-audit-and-next-lane.json)


**12 December · Sarvam’s owned exit.** The 4K CPU Job held about **2 GiB** resident at the last live sample. Available RAM went from **4.43 GiB** to **6.53 GiB** in about **0.50 s** across the exit. No app or cache was changed during observation. The next engine uses its own admission check. [Exact passive sample pair](../reports/2026-12-12-sarvam30-compact-coding-and-hindi-verified.json)

**12 December · passive exit and prefill controls.** In the Bolt `64/64` arm, Windows available RAM rose from **4.32 to 6.50 GiB** across **0.40 s** at owned process exit. The final native sample held about **2 GiB** resident. The observer changed no apps or caches. Qwen4’s next idle samples peaked at **6.758 GiB**, about **248 MiB** below the live editor’s minimum. [Exact process and passive samples](../reports/2026-12-12-bolt-e4b-batch-screen-verified.json) · [Live editor admission](../reports/2026-12-12-qwen4-after-bolt-batch-screen-deferral-verified.json)

**12 December · RAM allocation, prefix reuse and exit.** At the same 2 GiB working-set ceiling, changing Bolt from zero to four saved checkpoints restored **2,728** tokens after the middle edit and reduced prefill **109.93 → 58.44 s** with byte-identical answers. The exact repeat reused **5,686** tokens under both settings. Earlier matched cold samples measured **80.02 MiB** of retained state and about **81.62 MiB** more private commit. In the four-checkpoint arm, Windows available RAM rose from **3.89 to 6.12 GiB** about **0.35 s** after the owned process exited. This was a read-only observation. [All measured cases and memory samples](../reports/2026-12-12-bolt-e4b-5687-checkpoint-pair-complete.json) · [Retained allocation and commit](../reports/2026-12-12-bolt-four-checkpoint-cold-memory-overhead.json)

**12 December · verify real Bolt checkpoint reuse on a changed source.** The 5,687-token edit restored **2,728** tokens from a saved state. The matched zero-checkpoint arm reused zero. The later workbench requires fresh samples. The four current owned waiters held about **50.45 MiB** of private resident memory at median, with no trimming or process closures. [Live restore](../reports/2026-12-12-bolt-four-checkpoints-edit-restore-observed.json) · [RAM budget](../reports/2026-12-12-qwen4-ram-gap-vs-current-owned-waiters.json)

**12 December · separate Bolt checkpoint payload from physical RAM.** Four saved states held **80.02 MiB** of native payload. Process private commit was about **81.62 MiB** higher in the matched cold decode windows. Both processes stayed near **2 GiB** resident. Ambient Windows RAM was uncontrolled. [Matched samples](../reports/2026-12-12-bolt-four-checkpoint-cold-memory-overhead.json)

**12 December · observe the 5,687-token Bolt process release resident memory.** Available Windows RAM rose from **3.91 GiB** at the last sample with the owned server near **2 GiB** resident to **6.10 GiB** just after exit, **0.72 s** later. The matched four-checkpoint run was separately admitted. The observer left desktop processes and page lists alone. [Full cohort and RAM witness](../reports/2026-12-12-bolt-e4b-5687-zero-checkpoint-closed-and-passive-release.json)

**12 December · verify active-slot reuse at 5,687 tokens.** The exact repeat reused **5,686** tokens with zero saved checkpoints and produced identical output. The middle edit forced full prefill. The four-checkpoint arm will measure persistence after a change. [Measured results and registration](../reports/2026-12-12-bolt-e4b-long-repeat-and-batch-comparison-registration.json)

**12 December · Bolt's four-turn source cohort closed.** Cold, repeat and edit occupied **3,800** input tokens. Omission occupied **55**. The cache counts were **0, 3,799, 0 and 0**. The edited region and omitted-source response both matched. [Exact results and RAM minima](../reports/2026-12-12-bolt-e4b-2gib-source-cohort-complete.json)

**12 December · observe checkpoint-free active-slot reuse.** Bolt reused **3,799/3,800** exact-repeat tokens in the same slot with zero saved checkpoints. Its final was byte-identical. A middle edit forced the runtime to reprocess the full prompt. Test saved checkpoints separately on the longer rung to measure recovery after changes. [Exact cold, repeat, and changed-rule evidence](../reports/2026-12-12-bolt-e4b-2gib-cold-repeat-exact-cache-comparison.json)

**12 December · sample Bolt's 3,800-token decode.** Its matched 2 GiB cold attempt finished with all seven facts and six source mappings. The bound eight-sample window recorded about **568,000 process page faults/s** and **571,000 Windows transition faults/s**, while the E: logical-volume counter remained flat. The minimum available RAM in the window was **3.95 GiB**. Fault counts alone cannot establish SSD traffic. [Window and exact cold grade](../reports/2026-12-12-bolt-e4b-2gib-cold-pass-and-memory-window.json)

**12 December · observe GPT-OSS release its resident memory.** Windows available RAM rose from **4.49 GiB** at the last sample with the process holding **2.00 GiB** resident to **6.66 GiB** just after its owned Job exited, **0.55 s** later. Other desktop activity was uncontrolled. The observer used no app closures or memory trimming. [Exact Job and memory samples](../reports/2026-12-12-gpt-oss-guided-path-native-closeout-and-ram.json)

**12 December · compare Qwen4's admission gap with the remaining lab waiters.** Its lookup-table scope peaked at **6.677 GiB** available, about **330 MiB** short of admission across 21 samples. The three known downstream waiting processes held **97.66 MiB** in summed working sets and **64.47 MiB** private resident. The summed figure can count shared pages repeatedly. A waiter trim could not account for the recorded gap, and the desktop apps stayed open. The separate Continue scope rechecks its own admission. [Measured headroom and live handoff](../reports/2026-12-12-qwen4-table-deferred-editor-admission-active.json)

**12 December · compare Q4 and Q6 on the same SQLite prompt.** With a **1 GiB** cap, Q4 and Q6 reported **2.39** and **1.67 tok/s** cumulative decode in their sampled intervals. The median process fault rates were **476,099/s** and **532,766/s**, with zero E: volume reads in both samples. The windows cover different generated-token ranges, and the process counters include both soft and hard faults. [Bound counter comparison](../reports/2026-12-12-lfm3-q4-q6-sql-paging-volume-witness.json)

**12 December · same Q4 SQLite case across two caps.** The archived 4 GiB cap peaked at **1.23 GiB resident** during its cohort. It decoded this prompt at **15.57 tok/s** and exhausted 3,072 output tokens in **198.25 s**. The 1 GiB replay matched the visible answer so far. Between **2,096 and 2,138** generated tokens it recorded a median **476,099 process faults/s** and zero E: volume reads. The recorded fault count includes soft faults. A **1.25 GiB** replay is queued after Qwen4 with the same natural prompt. [Exact cross-cap evidence](../reports/2026-12-12-lfm3-q4-1gib-vs-4gib-sqlite.json)

**12 December · paging on the same Q4 SQLite prompt.** Near generated tokens **1,000–1,400**, the earlier 1 GiB CPU run decoded about **2.28 tok/s** with **454,375** process page faults/s. The replay measured **2.36 tok/s** with **470,607** faults/s. Median available RAM was **5.20 GiB** and **5.38 GiB**. The replay's observed text was an exact prefix of the earlier stream. The counters include both soft and hard faults. [Native log and memory windows](../reports/2026-12-12-lfm3-q4-sql-matched-paging-window.json)

**12 December.** QAD-Q4_0 on the frozen Python request held **1.00 GiB** resident. Its cumulative speed was **17.54 tok/s** after the first paging window and **13.99 tok/s** after the second. Process faults rose from **2,491** to **237,426/s**, while private residency rose from **28.47** to **42.13 MiB**. Q6_K on the same prompt and cap sampled **1.83 tok/s** and **583,092 faults/s**. All windows recorded zero E: drive reads. The counters include faults resolved from memory and cover different token ranges. They do not identify the page owner or establish the cause of the slowdown. [Bound native paging samples](../reports/2026-12-12-lfm3-qad-matched-ttl-paging-window.json)

**12 December.** During the LFM3 Q4 run, Windows reported **5,036 MiB** available, including **5,019 MiB** standby. All six waiting lab observers had **192 MiB** private working sets combined and still owned future steps. The standby pages are already available, and even the observers' combined private footprint leaves a large gap to the editor's 7 GiB admission threshold at this sample. No WSL guest memory process appeared in the counters. [Process and standby snapshot](../reports/2026-12-12-lfm3-invoice-grade-and-eight-row-matrix-queue.json)

**12 December.** The exact Q6_K 2 GiB TTL/LRU replay completed generation at **13.18 tok/s**. It reached the **3,072-token** cap in **235.09 s** without a complete final. The 1 GiB replay hit the whole-request deadline with about 2,176 generated tokens. The higher cap lets this configuration sustain more generation. The coding answer still needs a separate quality intervention and a completed output. [Final replay record](../reports/2026-12-12-lfm3-q6-2gib-output-cap-and-invoice-grade.json)

**12 December.** LFM3 Q6_K's 2 GiB repeat of the frozen TTL/LRU prompt reached **13.54 tok/s** at 1,784 native tokens. The 1 GiB run decoded at **1.82 tok/s** and timed out. The launch command, rendered prompt and request payload match exactly. This narrows the comparison to process residency plus uncontrolled Windows host state. The final output and behavior grade were pending at this sample. [Matched input and native counters](../reports/2026-12-12-lfm3-q6-sql-deadline-and-qwen4-lookup-match.json)

**12 December.** The active **1 GiB** LFM3 Q6_K TTL/LRU run held **1.83 tok/s** through the sampled window. It incurred about **583,000 process page faults/s**. Windows recorded about **0.91 page reads/s** and the E: volume recorded **zero logical read bytes** across the sample. The same weights previously decoded **12.68 tok/s** at a **2 GiB** ceiling on a different typed-source workload. A same-prompt repeat is registered with **2.0, 1.5 or 1.25 GiB** resident, depending on fresh admission. [Native counters](../reports/2026-12-12-lfm3-q6-low-residency-decode-counters.json) ? [Same-prompt retry](../reports/2026-12-12-lfm3-q6-ttl-higher-residency-registered.json)

**12 December.** During LFM3 Q6_K coding, three passive measurements found **4.32 GiB** available RAM at the median, including **4.17 GiB** standby. The single owned model held **1.00 GiB** resident. Grouped private residency measured **11.63 GiB** for VS Code and **8.43 GiB** for Edge. The inspected desktop and WSL groups had no identified lab-root command lines. No apps were closed and no caches or working sets were purged. This snapshot does not establish the cause of prior RAM stops. [Measured desktop and model residency](../reports/2026-12-12-lfm3-active-ram-and-desktop-ownership.json)

**12 December.** The first passive sample after Bolt's exact owned process exit showed **2,627.56 MiB** more available Windows RAM than the median of the last live samples. Six post-exit readings ranged from **6.55 to 6.97 GiB**. The smallest queued editor profile needs **7.25 GiB** available. The editor checks again after the ledger export. [Exact exit boundary](../reports/2026-12-12-bolt74-seven-cases-closed-and-passive-ram.json)

**12 December.** Seven samples during Bolt's efficient supplied-rule reasoning recorded median **91.33 MiB/s** of logical reads on E:, **3,001 Windows page-read operations/s** and **478,464 process faults/s**. The Windows and volume rates cover the host. Process faults also include memory-resolved faults. [Verified sampling window](../reports/2026-12-12-bolt74-supplied-rule-cohort-and-omission-start.json)

**12 December.** Measured eight registered lab waiters during Bolt inference across three read-only samples. Median summed working set was **297.0 MiB**, including **199.4 MiB** of private resident pages. Median private commit was **215.3 MiB**. The private resident figure quantifies those processes' footprint. The passive exit measurement will show the observed change in Windows available RAM. [Sample and process scope](../reports/2026-12-12-bolt74-verified-waiter-private-residency.json) [Microsoft counter definitions](https://learn.microsoft.com/en-us/windows/win32/api/psapi/ns-psapi-process_memory_counters_ex2)

**12 December.** All three Bolt SQLite modes held about **2.5 GiB** of process working set during their matched elapsed windows. The minimum Windows available RAM was **4.05 GiB** off, **3.99 GiB** on and **4.01 GiB** efficient. The attached observer will sample the exact owned model exit before the editor's independent admission check. Its pre/post-exit result is pending. [Three-mode Windows samples](../reports/2026-12-12-bolt74-three-effort-memory-and-passive-exit-registration.json)

**12 December.** In the matched Bolt 74B SQL windows, thinking off and on held the same **2.5 GiB** process working-set ceiling with about **4 GiB** of Windows RAM available at the sampled minima. The 4K CPU f16 slot reserved **32 MiB** for attention KV, double the 2K slot's **16 MiB**. Both reserved **164.69 MiB** for recurrent state. The process counters cover both memory-resolved and disk-backed page faults. [Measured resource window and grade registration](../reports/2026-12-12-bolt74-sql-residency-and-grade-queue.json)

**12 December.** With prior reasoning included or removed, both sampled windows held about **1,280 MiB** of process working set. Around 1,600 tokens the host E: median was **474.7 MiB/s** with the full history and **538.8 MiB/s** with old reasoning removed. Near 2,048 tokens the respective medians were **471.7 and 511.2 MiB/s**. The leaner request ended sooner and preserved the two exact facts. Run order and host-wide counters limit attribution of the I/O difference. [Verified paired replies and Windows samples](../reports/2026-12-12-qwen4-archive-thinking-retention-pair-closed.json)

**12 December ? measure Qwen4 prefill with a 1.25 GiB resident cap.** In the 8K q8_0 preserve arm, Windows sampled **1,600?1,632** and **2,080?2,112** processed input tokens. The median working set stayed near **1,280 MiB** and private commit near **976 MiB**. E: read at **474.7 and 471.7 MiB/s** across the host in these short windows. The runtime reserved **106.25 MiB** for attention KV and its sparse index, plus **63.09 MiB** for recurrent state. Whole-process counters leave individual arena residency unmeasured. [Exact Windows and native samples](../reports/2026-12-12-qwen4-archive-preserve-prefill-paging.json)

**12 December ? replay GPT-OSS low SQLite at 3 GiB resident.** With the same 165 uncached input tokens, visible text began at **164.80 s** and the answer finished at **277.61 s**. The earlier 2.5 GiB profile reached visible text at **228.34 s** and finished at **405.86 s**. The visible answer and reasoning matched exactly. The replay ended before the previously matched paging window. Desktop load and Windows cache state can differ across runs. [Closed timing comparison](../reports/2026-12-12-gpt-oss20b-harmony-low-ws3-replay-closed.json)

**12 December ? trim only seven sleeping lab waiters during Bolt transfer.** The summed working set in the settled samples went from **357.0 MiB** to zero reported resident pages. Available Windows RAM rose by **344.6 MiB**, and summed private commit stayed at **283.0 MiB**. At **86 s**, the same processes held **10.4 MiB** resident, and host availability was still **208.5 MiB** above the original median. It was **6.592 GiB**, below the **6.625 GiB** Bolt entry requirement. The downloader and all waiters stayed alive. Windows includes other desktop activity in the host-wide figure. [Exact samples and floor checks](../reports/2026-12-12-bolt74-live-transfer-idle-waiter-ram.json)

**12 December · verify the high-effort paging window on the same GPT-OSS process.** Across seven intervals per arm at roughly the same request age, median E: reads were **65.51, 76.77 and 53.56 MiB/s** for low, medium and high. The **2.5 GiB** resident cap and **165-token** prompt were shared. The scope preserves the fixed execution order and the host-wide nature of E: counters. [Three matched sampling windows](../reports/2026-12-12-gpt-oss20b-harmony-three-effort-paging.json)

**12 December · match the GPT-OSS decode sampling windows.** With the same **2.5 GiB** resident cap, identical input aside from the Harmony effort marker, and sampling ages within three seconds, median reads on E: were **65.51 MiB/s** for low effort and **76.77 MiB/s** for medium. Windows median page reads were **2,244 and 3,044 per second**. Counters cover the host and the medium arm followed low in the same process. The queued **3.0 GiB** low-effort replay changes only the resident limit and its corresponding RAM admission floor. [Matched counters](../reports/2026-12-12-gpt-oss20b-low-medium-matched-paging.json) · [Replay settings](../reports/2026-12-12-gpt-oss20b-ws3-matched-sql-replay-preflight.json)

**12 December · sample GPT-OSS decoding at 2.5 GiB resident.** Seven read-only intervals in the low-effort SQLite request recorded median **410,105 process faults/s**, **2,244 Windows page reads/s** and **65.51 MiB/s** reads on E:. Unlike the prior Mistral window, E: was reading throughout. The Windows and volume counters include other processes. At the median, **99.43%** of available RAM was already reclaimable standby. Keep standby intact and compare the exact request at a larger admitted working-set limit before attributing the slowdown to the limit. [Native identity, request and counter window](../reports/2026-12-12-gpt-oss20b-low-sql-decode-paging-window.json)

**12 December · observe the last full-residency sample and Mistral's exit.** Windows reported **4.12 GiB** available while the owned process still held **3.50 GiB** resident. It reported **7.80 GiB** available **1.61 s** later, after exit. The intermediate sample held **0.72 GiB** resident. These are whole-system readings with other desktop activity uncontrolled. No cache purge or application closure was used. [Three-case closeout and passive RAM boundary](../reports/2026-12-12-mistral-frozen-code-closeout-and-passive-ram.json)

**12 December · distinguish memory faults from disk reads during Mistral's TypeScript decode.** The 3.5 GiB profile's median **546,372 process page faults/s** coincided with zero E: reads over all seven sampled intervals. Windows reported a median **564,047 transition faults/s** and **10 page reads/s** across the host. Reclaimable standby was **97.8%** of sampled available RAM at the median. These short, host-wide counter windows inform the replay plan. The 640 MiB reserved KV still needs separate physical page measurement. [Mistral window and prior Magistral comparator](../reports/2026-12-12-mistral-typescript-live-paging-window.json)

**12 December · sample Windows RAM between the two Coder scopes.** The last sample from the coding run showed **7.00 GiB** available. After its owned server closed, the two samples that admitted the next scope showed **8.45 and 8.39 GiB**. This is a passive system-level observation. Other desktop activity was uncontrolled. [Coder closeout and fresh admission](../reports/2026-12-12-coder32-q8-frozen-code-closure-and-file-handoff.json)

**12 December · estimate resident pages in Coder's exact weight file.** During the compact Python case, three independent 32,768-page samples of the mapped GGUF gave point estimates of **1.47–1.50 GiB**. All sampling intervals overlapped the upper bound from Windows' roughly **1.5 GiB** total process reading. Four full snapshots failed the agreement check and were excluded. The runtime reserved **544 MiB** for q8 KV. Physical KV pages need their own address-based measurement. [Sampling observations and method](../reports/2026-12-12-coder32-q8-mapped-weight-estimates-and-residency-replay.json)

**12 December · sample Coder's compact decode window.** The mapped **8,604.31 MiB** weight arena and **544 MiB** CPU q8 KV allocation shared a process capped at **1.5 GiB resident**. During **34.14 s** of SQLite decode the process recorded **8.63 million page faults**. E: registered **26.03 GiB** of reads across the volume. Output grew by **12 characters**. The process fault counter includes soft and hard faults. Per-file tracing would be required to assign the disk traffic. [Passive samples and deadline](../reports/2026-12-12-coder32-q8-sqlite-deadline-and-paging.json)

**12 December · observe RAM after the isolated grader exits.** With the Tandem compiler still running, Windows reported **5.34 GiB** available in the last sample with WSL's VM present and **6.83 GiB** when it was first absent **11.12 seconds later**. No process was terminated for the measurement. Other desktop activity was uncontrolled. Use a fresh system sample for each new model's admission. [Grader and passive RAM samples](../reports/2026-12-12-flint11-ttl-constructor-diagnostics.json)

**12 December · check the trim again 6.2 minutes later.** The same seven waiting Python processes held **13.8 MiB** resident, compared with **348.9 MiB** before the trim. Private commit was **273.6 MiB**. Windows reported **7498.6 MiB** available in the follow-up, a **245.6 MiB** drop relative to the pre-trim median. The build was still live. Admission continues to use fresh RAM and commit readings. [Follow-up receipt](../reports/2026-12-12-serial-waiter-trim-follow-up.json)

**12 December · measure a wider task-owned waiter trim.** Seven sleeping controllers stayed live throughout the test. Their summed resident working sets fell from **348.9 MiB** to **2.7 MiB** in the settled interval. Private commit held at **273.6 MiB**. Whole-host available RAM moved **+82.5 MiB** in the immediate samples and **+332.8 MiB** after settling. The active compiler and normal desktop activity continued during the observation. Model admission still uses fresh readings. [Evidence](../reports/2026-12-12-verified-serial-controller-working-set-trim.json)

**12 December · close the matched DeepSeek TTL/LRU memory replay.** At 3.0 and 4.5 GiB, the same 155-token request first showed text at **135.17 s** and **157.88 s**. The streams contained **1,193** and **1,131** visible characters. The 4.5 GiB outcome was **incomplete** with `whole_prompt_deadline`. The owned Job closed with unchanged monitored history. The originals retain their separate behavior dispositions. [Closed replay](../reports/2026-12-12-r1-ttl-lru-matched-ws3-ws45-closeout.json)

**12 December · measure the active 4.5 GiB DeepSeek replay.** The exact 155-token Python request first showed text at **157.88 s**. During three live samples Windows reported **4098–4199 MiB** available and **99.4%** median standby share. The process held about **4.5 GiB** resident and reported **515,569** median page faults per second, compared with **741** Windows page reads per second across the host. The direct weight-page probe deferred when availability dipped under its 4 GiB observation floor. [Evidence](../reports/2026-12-12-r1-ws45-active-paging-and-memory-window.json)

**11 December · close the matched Qwen4 stock/trace residency sweep.** Both 16K CPU q8_0 Jobs closed with all five request and output pairs identical. The 1K middle edit sampled **15.8 MiB** in the named arenas, the 3,072-token cold request sampled **57.4 MiB**, and omission sampled **17.3 MiB**. Allocation stayed fixed. All five inputs reprocessed in full with checkpoints disabled. Both 8K profiles deferred at the 9 GiB load floor. Flint's resumed queue has the exact closed Qwen4 receipts. [Matched outcomes and complete page evidence](../reports/2026-12-11-qwen4-16k-kv-page-sweep-closed.json)

**11 December · measure Qwen4's physical cache residency on Windows.** The verified 16K CPU q8_0 runtime had **70,555 resident pages** across attention, sparse index and recurrent state at readiness. After the exact **1,024-token** cold input, **15,928 pages** remained resident. The three allocated ranges stayed fixed. The stock and traced runtime returned the same one-token output. The exact repeat processed all 1,024 input tokens again and its sample held **61.0 MiB** in the three buffers. [Live page counts and ownership](../reports/2026-12-11-qwen4-trace-first-live-cache-pages.json)

**11 December · close both Magistral arms and verify the restored Flint handoff.** The explicit-thinking SQLite request stopped at **632.02 s** of recorded events with **247** visible characters and no grade. Available RAM rose **2.81 GiB** in the first passive sample. The original Flint waiter rejected a clean collector-disposition. A fresh attempt accepted both verified closures but observed only **7.11 GiB** against **7.625 GiB** required. [Exact paired scope and restored admission](../reports/2026-12-11-magistral-thinking-ram-stop-flint-handoff-recovered.json)

**11 December · link the Qwen4 trace and start the 16K stock control.** The traced CPU DLL matched all 270 stock exports, direct imports and the rest of the runtime. Both 8K arms deferred at the 9 GiB RAM admission. The 16K stock control processed all 1,024 tokens on the exact repeat and middle edit with saved checkpoints off. The native log records full reprocessing. Actual traced page data is pending. Flint at 3.5 and 2.5 GiB and the two isolated SQLite grades will run after this Qwen4 queue closes. [Build and live control evidence](../reports/2026-12-11-qwen4-trace-dll-linked-and-stock-prefix.json)

**11 December · close the first Magistral arm and start the matched thinking cue.** The TypeScript run stopped at **2.99 GiB** available. Its last visible event was at **891.59 s**, with **893** partial characters and no behavior grade. The exact CPU Job closed with unchanged monitored history. Available RAM rose **3.65 GiB** in the first passive exit sample, including any coincident desktop activity. The new arm passed fresh admission and sent the same SQLite question with only its system message changed. The new native render has **133** input tokens. [Exact stop, passive RAM samples and matched next request](../reports/2026-12-11-magistral-concise-arm-ram-stop-and-thinking-start.json)

**11 December · measure Magistral's active TypeScript paging.** Seven samples from the same exact 199-token request show a median of **443,747 process page faults/s** and **65 Windows page reads/s**. E: median reads were **0.24 MiB/s**. Standby was **99.1%** of Windows available memory, which already includes it. These counters describe a short shared-host window. [Exact native request and seven read-only samples](../reports/2026-12-11-magistral-typescript-paging-window.json)

**11 December · register the paired Qwen4 cache residency probe.** Stock and traced CPU runs use the same q8 cache and one 8K or 16K slot. Measure readiness, 1K cold, exact repeat, a middle edit, 3K cold and source omission. Preserve the actual occupied and cached tokens, one-token output, each named arena's resident pages and their deduplicated union. Ten synthetic requests and five invalid arena fixtures passed their expected controls. The live observer waits for the linked DLL and verified native closure before admission. [Exact scope and controls](../reports/2026-12-11-qwen4-direct-cache-probe-controls-and-queue.json)

**11 December · prepare direct Qwen4 cache residency measurements.** The pinned b13016 CPU build has separate attention, sparse-index and recurrent buffers. The opt-in trace records their host address ranges for page queries. The isolated patch applied cleanly and its two reconstructed sources match byte for byte. The 47 stock link inputs and 10 runtime files passed their hash checks. A two-object replacement build waits for the exact Magistral replay to close or defer. The linked DLL, runtime parity and live page measurements are pending. [Trace patch and controls](../reports/2026-12-11-qwen4-host-arena-trace-preflight.json)

**11 December · identify what occupied Magistral's CPU working set.** Three Windows snapshots during the 175-token Python request counted **3.30 to 3.34 GiB** of resident pages in the exact 6.29 GiB GGUF mapping. That was **94.9% to 96.0%** of the measured process working set. All other resident pages totaled **142.5 to 182.6 MiB**. The configured 640 MiB f16 KV arena is a native reservation. The probe did not identify its physical pages. The two-MiB file test passed with zero false matches and the live probe left the desktop and server running. [Snapshots and controls](../reports/2026-12-11-magistral-mapped-weights-working-set.json)

**11 December · compare clean model exit with an isolated waiter trim.** The 3 GiB CPU Job closed and Windows available RAM rose by **3.03 GiB** in a passive two-second sample. Once idle, the lab trimmed two verified waiting controllers. Their combined reported working sets fell by **94.4 MiB**, while system available RAM rose by only **1.7 MiB** in that observation window. Both controllers stayed alive. These are whole-system changes across short sequential windows. [Measured exit and trim receipts](../reports/2026-12-11-r1-cap0-frozen-code-arm-closed.json)

**11 December · measure DeepSeek decode memory pressure.** At 3 GiB resident during the TypeScript request, the process median was **557,899 page faults/s**, while whole-host page reads had a median of **438/s**. A second seven-sample window measured zero E: read throughput. About **98.9%** of the sampled available RAM was standby cache, which Windows already counts as available. The comparison leaves apps and cache in place. The same 155-token TTL/LRU request is queued at 4.5 GiB resident with an 8.625 GiB load floor and the existing 3 GiB stop floor. [Passive samples and matched preflight](../reports/2026-12-11-r1-ts-paging-and-ws45-preflight.json)

**11 December · disk admission uses observed free space.** NTFS compression preserved the SHA-256 of two inactive CUDA DLLs and recovered 217 MiB of their file allocation. Available E: space nevertheless fell by about 755 MiB over the combined windows. Its cause remains unverified. Counting large runtime paths separately also overstated their footprint by 1.82 GiB because five paths repeated file records under hard links. Exact local previews of 31 published tables then recovered 483 MiB of volume free space and restored the 5 GiB reserve. [Physical runtime allocation](../reports/2026-12-11-cold-runtime-compaction-and-volume-stop.json) · [Volume recovery](../reports/2026-12-11-published-table-preview-space-recovery.json)

**10 December · sampled disk reads during compact Qwen3 file inference.** During a **17.15 s** window inside one native Qwen3-14B file turn, the E: volume averaged **0.086 MiB/s** and about **1.43 read operations/s**. The model process held **4.00 GiB** resident and its total page-fault counter increased about **213,000 times/s** over the matching process interval. The fault counter includes in-memory page faults, and the volume counter includes all processes. Use the result to isolate working-set effects in the next matched trial. A full cold versus warm I/O comparison remains open. [Counter window and scope](../reports/2026-12-10-qwen3-14b-iq3-file-counter-window.json)

**10 December · apps-open headroom is a measured input.** Five scheduled runs deferred at about **5.03 to 7.53 GiB** available RAM on the **63.91 GiB** Windows host. The Devstral 4K run allocated **640 MiB** of CPU f16 K/V and reached **4.50 GiB** total residency. It stopped after availability reached **2.89 GiB**. The separate Qwen3-0.6B Q8 file run held a **448 MiB** CPU f16 arena and peaked at **1.12 GiB** process residency. Windows retained **5.02 GiB** available at its lowest sample, so that workflow could finish. The final still missed the instruction-file path and scored poorly. [Admission samples](../reports/2026-12-10-qwen3-14b-lowbit-rotation-and-admission.json) · [Devstral RAM stop](../reports/2026-12-10-devstral-small2507-iq2-cpu-files.json) · [Tiny Qwen file result](../reports/2026-12-10-qwen3-06b-q8-cpu4k-six-file-grounding.json)

**10 December · configuration, occupancy and reuse on Qwen4.** The one-slot q8_0 CPU profile reserves **106.25 MiB** for attention plus index at 8K and **212.50 MiB** at 16K. Its current recurrent state remains about **63.09 MiB** in both. Occupied inputs increase as the server processes actual messages inside these reservations. Stored checkpoints add independent buffers, each about **63.094 MiB** in this profile. Windows working set also includes mapped weight pages and other process buffers. [Measured 8K and 16K allocations](../reports/2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

Four checkpoints at 1,024-token spacing retained **252.376 MiB** and reused **3,009 of 6,236 tokens** after a middle change. The two-checkpoint run at the same spacing retained **126.188 MiB**, evicted the usable prefix and processed all 6,236 tokens. The four-checkpoint edit prefilled **3,227 new tokens** and answered correctly in **570.92 s** with the same JSON bytes and 229 output tokens. The two-checkpoint edit took **889.36 s**. Both were bounded to 4 GiB working set. The four-checkpoint runtime reached **1.206 GiB** private commit with **5.08 GiB** available host RAM at its lowest sample. This is reuse inside one live slot with supplied conversation turns. Actual client file discovery, saved changes and persistent history have separate tests. [Four-checkpoint measurement](../reports/2026-12-10-qwen4-multiturn-6236-cp4-spacing1024-closed.json) · [Matched two-checkpoint measurement](../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing1024-closed.json)

The first four-turn context control fed **6,236 actual input tokens**. The exact repeat restored **6,232 tokens**, cutting native prefill from **728.73 to 1.47 s** and the whole reply from **852.66 to 117.94 s**. Both outputs match byte for byte. Two saved checkpoints total **126.188 MiB** and both occur after the edited instruction, so the edited turn invalidated them and had **zero reused tokens**. The new rule was correct after **764.06 s** of prefill and **931.14 s** overall. Omitting the source yielded exact `UNKNOWN`. The 4 GiB CPU working-set ceiling held. Peak private commit was **1.08 GiB**, and system available RAM went from **11.16 GiB** at admission to a **6.06 GiB** sampled minimum. Those host counters include other activity. The verified loaded runtime modules used CPU only. [Closed native memory and response series](../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing8192-closed.json)

Between the two runs, available RAM rose from **6.48 to 10.65 GiB** across a roughly **61 s** interval. The last process sample was **4.00 GiB** resident and its owned process had exited before the next admission. Available commit rose **1.03 GiB** while reported available VRAM moved by **4 MiB**. These readings include other desktop activity. [First job closure](../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing8192-closed.json) [Next admission](../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing1024-closed.json)

For this Qwen4 one-slot profile, linear extrapolation of the measured q8_0 attention and index arenas gives **425 MiB at 32K**, **850 MiB at 64K** and **1,700 MiB at 128K**. These projections exclude recurrent state, saved checkpoints, weights, working buffers and Windows. A fully occupied 128K cold prompt would take about **3.2 hours** at the measured 16K-slot prefill rate of 11.46 tokens/s if that rate held. The completed run used **12,267** input tokens. Score actual file delivery and history at each larger size before counting that capacity as usable. A large but unoccupied slot and a large new prompt impose different costs. [Measured 16K CPU run](../reports/2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

The compact models have different buffer shapes. LFM3 Q4 reserves **29 MiB** attention at 2K and **101 MiB** at 8K. The 8K case also uses **0.61 MiB** recurrent state. Bolt Q4's first 2K CPU slot uses **77 MiB** f16 attention with 3.16 GiB peak working set. Model architecture, cache type, configured slot and actual message delivery each matter when estimating usable context. [LFM3 qualification](../reports/2026-12-10-lfm3-q4-cpu2k-first-qualification.json) [LFM3 8K](../reports/2026-12-10-lfm3-q4-cpu8k-frozen-full12-and-thinking.json) [Bolt 2K](../reports/2026-12-10-nemotron-bolt-e4b-q4-first-cpu-qualification.json)

**7 December · residency can dominate dense CPU decode.** Gemma 3 12B maps **7,694.64 MiB** and allocates **528 MiB** of 2K f16 KV at three working-set limits. Observed peak residency moves from **5.50 to 7.25 to 8.11 GiB**. Exact Hindi decode moves from **0.254 to 0.293 to 2.121 tok/s**. At the highest ceiling, the process retains more of the mapped data and its sampled total page-fault counter is substantially smaller. The Windows counter includes both soft and hard faults. [Matched Gemma residency test](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md#working-set-comparison)

At a 4K slot with an actual 1,030-token prompt, the same Gemma allocates **656 MiB** of CPU f16 KV or **348.5 MiB** in q8_0. The f16 repeat reuses **1,029 tokens** and delivers an unchanged fenced answer with 7/7 facts and 6/6 source mappings. A middle edit triggers full reprocessing in both default-SWA profiles. Native reservation, occupied token counters and total Windows working set measure different quantities. Physical pages within isolated KV buffers remain unmeasured on this model. [Matched Gemma KV trial](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md#actual-context-and-cache-precision)

The pinned `b11838` source allocates the normal KV arena during initialization, then clears it through the backend. The standard CPU backend writes across the allocated buffer with `memset`. This explains why the measured allocation is already present before a prompt. The count of valid token positions grows as new context is processed. Windows can change how many of those pages remain resident under pressure. Retention also depends on the model's attention window and whether the client resends instructions and history. [KV initialization](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-kv-cache.cpp#L282-L295) · [CPU buffer clear](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/ggml/src/ggml-backend.cpp#L2518-L2534)

Under Gemma 12B's staged 4K source workflow, full SWA raises CPU q8_0 allocation from **348.5 to 816 MiB** and sampled working set from **7.95 to 8.40 GiB**. The default arm repeats the whole prompt on each growing turn. The full-window arm reuses **344 of 511** tokens on the third turn and **1,181 of 1,739** in its final questionnaire. It prefilled six exact files within the run window versus four in the default arm. The final reply still reached the 220 s deadline. [Staged paired controls](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md#read-only-file-adapter)

**7 December · Dory loop count changes KV even when weights and context stay fixed.** At a 2K slot with CPU f16 K/V, one pass reserves **207 MiB** and two passes with separate caches reserve **322 MiB**. Two passes with `last_loop` restore the **207 MiB** allocation. Native graphs still execute two passes and produce different raw text. Test source and code quality on the exact cache mode before relying on the memory saving. [Matched Dory loop and placement evidence](tasks/2026-12-07-dory-4b/dory-4b-q5.md#matched-loop-and-cache-measurements)

At two Dory loops, doubling the configured slot from **2,048 to 4,096** took global KV from **112 to 224 MiB**. Sliding KV stayed at **210 MiB** with the same window and batch. The 4K file workflow grew from **630** to **2,208** rendered input tokens across real tool turns inside the same reservation. Peak process residency was **3.32 GiB**, and Windows reported at least **11.42 GiB** available during that run on the 64 GiB machine. The whole-process reading includes weights and other buffers. Measuring physical KV page growth would require instrumenting the allocator ranges and sampling their resident pages independently. [4K native file run](../reports/2026-12-07-dory-4b-q5-cpu-4k-loop2-linked-files.json)

The pinned Dory runtime clears each KV buffer after allocating it. Its ordinary CPU backend zeroes the buffer's entire byte range at startup. That implementation can touch pages before the first prompt. Later turns fill more cells inside the reservation, while Windows can trim or reclaim resident pages independently. The same 4K profile with full SWA raised sliding KV from **210 to 672 MiB** and peak process residency from **3.32 to 3.77 GiB**. [Allocator](https://github.com/brianchmielNV/llama.cpp/blob/98a74c97ea09ac72f6ceda1559808fc0a2f447ce/src/llama-kv-cache.cpp#L285) · [CPU buffer clearing](https://github.com/brianchmielNV/llama.cpp/blob/98a74c97ea09ac72f6ceda1559808fc0a2f447ce/ggml/src/ggml-backend.cpp#L2499) · [Matched allocation and process peaks](../reports/2026-12-07-dory-4b-q5-cpu-4k-loop2-linked-files-budget128-swa-full.json)

At four Dory loops, the same 4K slot reserved **384 MiB global and 360 MiB sliding**, with a **3.63 GiB** sampled peak working set before the recording stopped. Its matched 178-token code reply began after **134.281 s**. The run has no complete answer. [Four-loop allocation and partial result](../reports/2026-12-07-dory-4b-four-loop-coding-interruption.json)

The Windows page sampler passed a demand-zero control. An owned 2 MiB allocation showed **0, 256 and 512 resident pages** before writes, after touching half the pages and after touching the whole range. The next Dory experiment uses a diagnostic CPU binary that identifies the allocated KV ranges. Sample at readiness after the initial buffer clear, then after cold, repeated, edited and omitted prompts while recording actual retained tokens. This measures how many pages are resident before the first prompt and how that count changes with subsequent inputs. The test requires a separately qualified diagnostic build and context replay. [Sampler and procedure](../experiments/cpu-memory/README.md#cpu-cache-page-residency-control) · [Measured Windows control](../reports/2026-12-07-windows-kv-page-sampler-control.json)

**7 December · Olmo f16 versus q8_0 in RAM.** With Flash Attention and full SWA on, q8_0 reduced the 2K CPU allocation from **1,024 to 544 MiB** and sampled process residency from **4.58 to 4.11 GiB**. Both arms reused **1,014** tokens on the same repeat and **443** after the same middle edit. The f16 middle response had six exact paths inside an unchanged JSON fence. The q8_0 version prefixed every path with `File: `. Both returned the fresh value and all seven facts inside fences. This pair measures allocation and logical occupancy, with per-token physical cache growth still unmeasured. [Paired result and settings](tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md#f16-and-q8_0-with-flash-attention-enabled)

**7 December · identical slot capacity can carry very different KV reservations.** CPU f16 at 2K used **256 MiB** for Param-1 and **1,024 MiB** for Olmo 3 7B Think. Olmo split that total between **256 MiB global** and **768 MiB sliding**. Param-1's 4K slot reserved **512 MiB** with the same 573- and 814-token requests, the same 574 reused tokens on the second turn, and byte-identical answer text. Actual prompt occupancy, resident bytes and reserved KV capacity are three distinct measurements. [Param-1 2K and 4K](tasks/2026-12-07-param1-instruct/param1-q4.md#linked-github-and-claude-rules) · [Olmo native KV allocation](tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md#model-and-kv-details)

Olmo's measured process residency was **4.58 GiB** with the 5.5 GiB ceiling. At 3 GiB the process reached its working-set limit and timed out on both short requests. The larger ceiling yielded about **4 tok/s** with the same f16 allocation and the same prompts. The process working set includes mapped weights, buffers and other pages. The host still reported at least **7.64 GiB** available in the larger-residency trial. [Exact residency pair](../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

**Olmo reuse depends on the sliding-window cache state.** With the same 2K slot, prompt and f16 type, adding `--swa-full` changed the exact repeat from full prefill and timeout to **1,014 reused tokens out of 1,015** and first visible content in **0.375 s**. A middle edit reused 443 tokens and retained the fresh value inside the fenced answer. Both jobs reserved **1,024 MiB** of KV and peaked at about **4.58 GiB** process residency. The result is specific to this slot and graph. [Baseline](../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context.json) · [Full SWA](../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context-swa-full.json)

The separate two-checkpoint arm restored **1,010** repeat tokens and retained **zero** on the same middle edit. Checkpoints raised peak process residency to **5.32 GiB**. At this tested slot, full SWA preserved more of an edited conversation. Retest both choices separately on larger capacities because the allocation tradeoff can change. [Checkpoint and memory evidence](../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context-swa-checkpoints2.json)

**3 December matched Dhir5B CPU cache comparison:** the same Q4 weights,
16K capacity and no-repack controls allocate1120MiB f16 versus595MiB q8 KV.
The f16 arm completes all12 cold/repeat/edit/omitted variants through8199
actual input tokens. q8 completes the eight1K/4K variants with matching facts
and citations;8Kcold reaches its600s deadline unfinished and three later
variants remain unrun. At4K input, cold stream time is76.781s f16 versus
189.922s q8. These single paired diagnostics show a525MiB allocation saving
with a latency cost on this CPU path, not a universal quantized-KV speed rule.
See the [f16 receipt](../reports/2026-12-03-dhir5-q4-context16k-f16-no-repack.json)
and [q8 receipt](../reports/2026-12-03-dhir5-q4-context16k-q8-no-repack.json).

Sampled private-memory peaks are1.231GiB f16 and0.719GiB q8; resident peaks
are3.627/3.088GiB. KV allocation stays constant while token counts change.
Neither process counter identifies physical KV pages separately. Cache reuse
does not supply missing history; both omitted-history controls correctly answer
UNKNOWN. Correct supplied-context recall coexists with Dhir5B's weak actual
file-tool result, so more capacity cannot be credited with fixing retrieval.

**3 December GPU comparison:** Dhir2B Q4 with29/29layers allocates1220.44MiB
model weights,448MiB f16KV and17MiB compute onCUDA0 at4K. In its completed
four-task coding screen, sampled process residency peaks at1.620GiB and private
commit at2.430GiB; system available commit bottoms at2.485GiB. These measures
overlap and must not be added as a total model footprint. The cache is reserved
at load; this GPU run is not a growing-context ladder.

Q8's GPU greeting control logs2057.47MiB weights and the same448MiB KV, but
available Windows commit falls from4.983GiB to0.995GiB and the owned guard stops
it. At the stop, physical RAM remains about7.17GiB available and the trial's
minimum freeVRAM is2171MiB. FreeVRAM alone did not determine admission.
The completed greetings do not qualify that profile. See the
[frozen comparison](../reports/2026-12-03-dhir-cpu-gpu-greetings.json).

New, unrun4K clones require5GiB freecommit forQ4 and6GiB forQ8. Planned16K
GPU f16/q8 profiles require6.25/5.5GiB forQ4 and7.5/6.5GiB forQ8. Estimates
include the measured private-memory peak, added KV allowance and desktop margin;
charging the added GPU KV against commit is conservative budgeting, not proof
of its exact Windows accounting. Existing measured profiles and stop floors
are preserved. No16K GPU result follows from these estimates.

**2 December2026, Dhir2B CPU4K:** the verbose publisher-runtime log records
**448.00MiB CPU KV allocation at load**, before the file question. The completed
Q4 file probe later reaches3,669input tokens and252output tokens inside that
4,096-token reservation. It reads five of the six required files, repeatedly
opens some sources and returns incorrect configuration defaults. This is not
evidence that4K KV was exhausted. Allocation, occupied tokens, actual retrieval
and answer accuracy must remain separate measurements. Raw log:
`local-data/2026-12-02-expansion/dhir-q4-cpu4k-file-b/server/runs/`.
The controlled 1K ladder now completes cold, repeated, edited and omitted-history
requests. The three sourced requests each contain 1,056 measured input tokens;
the repeat reuses 1,055, the middle edit reuses 449, and the separate omitted
request contains 43 input tokens with no reuse. Cold/repeated first-content
latency is 9.813/0.156 seconds; client-stream completion takes 25.485/15.672 seconds.
These are cache observations, not correctness scores or a 16K qualification.
See the [Dhir record](tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md).

This answers the allocation question: the engine reserves its 448 MiB cache
before the conversation grows. More processed tokens can occupy that reservation
without a matching increase in total allocated bytes. Process residency and
Windows commit are separate counters. At loaded-empty in this run, the process
held 2.474 GiB resident and 1.345 GiB private memory. The live API does not expose
physical used KV bytes; slot token counts must not be relabelled as that measure.
Cache reuse also does not automatically deliver omitted files or persist chat
across requests that do not include their history.

The first ladder attempt was [rejected before load](../reports/2026-12-02-dhir-q4-context-capacity.json):
9.307GiB available physical RAM, but2.317GiB available Windows commit against a
3GiB gate. No engine was started, so these are desktop capacity counters rather
than model resource usage. Q8's earlier file workflow did reach its4096-token
ceiling (4007input+89output) and ended without a complete answer; that is a
different failure from Q4's incorrect but completed answer. Do not treat both as
forgetting caused by low-bit weights. The later CPU16K q8 trial now confirms
**952.00 MiB at load** (476 MiB each for K and V), compared with the still
unmeasured16K f16 estimate of1792MiB. Loaded-empty process residency is2.969GiB
and private memory1.844GiB. The trial subsequently completes1K/4K/8Kvariants,
then times out during12Kcold prefill at the600second cap; its owned stop is normal
with no new monitored event. Whole-run sampled peaks are2.997GiB resident and
1.853GiB private commit. At8K, reuse covers8198of8199input tokens and reduces
client first text459.875→0.344s. The returned answers still fail strict JSON
format; at4K facts pass7/7but exact source mappings fail0/6. See the
[reviewed context receipt](../reports/2026-12-02-dhir-q4-context16k-a.json).
Memory capacity, reuse speed and correct source handling are separate results.
The q8 block scales make its payload53.125% of f16, rather than exactly half.

A second attempt preserved a collector calibration error: its bare greeting
completed, but token counting omitted the native BOS token. The corrected
collector asks the runtime tokenizer to insert special tokens and verifies exact
agreement with reported usage. It never adds a guessed one-token offset or
retroactively repairs the failed receipt. All four subsequent 1K cases pass
that calibration check and end with a normal owned stop.

The following10November allocation snapshot is historical, not a currently
running process:

10November active Flint72K configuration, separate from Gemma below: its runtime
reserves1071MiB GPUq8 KV for73,728global cells plus27.89MiB for768sliding-window
cells,1098.89MiB total (about1.073GiB). CUDA model1551.39MiB, compute175.35MiB
and the separate1536MiB-budget expert cache (1531.97MiB actually allocated)
also occupy device memory. These
allocations are established at load; generated tokens occupy reserved cells.
At16:07IST the sampled system had10.827GiB availableRAM,30.136GiB commit headroom
and1938MiB devicefreeVRAM; serverworking set3GiB/privatecommit5.408GiB. Those
overlapping counters cannot be added, and system-wide used memory includes
Windows and open applications. The router's16K output exhaustion at1704input
is not evidence of KV capacity exhaustion. This active-run snapshot is not a
completed resource/quality qualification; full results belong in Flint's report.

Allocated context and tested input length are different measurements:

| Run | Largest measured input | What the evidence supports |
|---|---:|---|
| [Flint native private audit](../reports/2026-11-09-flint-native-private72k.json) | 46,388 tokens | Source-heavy workflow scored31/36; five continuations reused the full prior prefix, the last only part. Final generation adds6,516tokens. This does not qualify all73,728cells |
| [Flint changed-file history](tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | 10,224 tokens | Completed answer retains markers and actually reopens the revised file; December2 review scores8/8 in the separate native72K completion report |
| [Gemma12 private audit](../reports/2026-11-10-gemma12-complete-off72.json) | 2,052 tokens | No linked-file tool reads despite72Kcapacity. Its13/36 result concerns retrieval/instruction behavior, not a measured long-context limit |

Larger reservations cannot retrieve files by themselves. A model must receive
their text or request a tool read, and it must refresh changed files even when
older contents remain in a reusable prefix. Full-capacity recall, source
freshness and cache reuse therefore need separate evidence.

During Flint's CSV generation, three read-only Windows counter samples at
12:17:32-12:17:44 UTC recorded183,265-264,536 process faults/second,
157-1,363 system page-read operations/second and8,524,944-28,440,688 E:-volume
read bytes/second. Process I/O reads were reported as zero, which does not
exclude mapped-file paging. These scopes differ and include other applications;
the samples neither attribute all reads to Flint nor establish SSD saturation.
They are not an integrated trace. The extra counter queries add instrumentation
overhead within that coding case. Raw observations are preserved in ignored
`local-data/2026-11-10-resumed/flint-native72-csv-paging-samples.json`.
The planned larger-residency comparison must use complete-answer timings and
equivalent instrumentation before attributing a performance difference.

10November72K Gemma12 CPU-KV launch: global cache612MiB for73728cells,
sliding-window cache212.5MiB for1280cells; total824.5MiB allocated at load.
Its32K predecessor allocates484.5MiB. This is reserved capacity, not RAM
growing one allocation per incoming token. Context occupancy can rise inside
that reservation. CUDA weights4573.66MiB and compute258.96MiB remain onGPU.
The first active sample shows4GiBprocessworking set,6.804GiBprivatecommit,
11.255GiBsystemRAMavailable and1180MiBdeviceVRAMfree. These overlapping
counters must not be summed. The72K quality evaluation subsequently completed:
public42/60,private13/36,coding5/12. Its private prompt had only2052input
tokens and no linked-file reads, so that result does not test72K recall.
Across all three suites minimum available RAM was10.967GiB, availablecommit
28.281GiB and devicefreeVRAM1119MiB. No resource floor triggered.
[Complete measured profile](../reports/2026-11-10-gemma12-complete-off72.json).

Placement also affects execution. In the pinned runtime, no-KV-offload maps
to offload_kqv=false; the non-flash graph explicitly places the KV-to-attention
path onCPU, while the flash path has its own scheduling. Do not describe
this flag as a universal memory-only switch with a fixed20%cost. Our measured
buffers establish placement, not an operation-by-operation backend trace.
Sources: [parameter mapping](https://github.com/ggml-org/llama.cpp/blob/e6192de0a62b73f566f825ecb531f7e4fe699eae/common/common.cpp#L1643)
and [attention graph](https://github.com/ggml-org/llama.cpp/blob/e6192de0a62b73f566f825ecb531f7e4fe699eae/src/llama-graph.cpp#L2776).

10 November Gemma file-workflow follow-up: native-off reuses 9,607 of 9,709
input tokens in the second user turn, processing 102 new tokens in 2.305s.
Native-on reuses only 79 of 9,779, processing 9,700 in 90.651s. Both profiles
have the same 32K capacity and mixed q8 KV. The embedded template removes
earlier reasoning when the next user message arrives with preservation false;
the cache difference is consistent with that changed serialized prefix.
This is separate from generation cost and from occupied/reserved KV memory.
Both modes still fail to reopen the changed runtime file. Preserving a prefix
does not establish source freshness or a correct answer. A preservation
control must inspect the actual template and completed workflow before any
default is changed; do not assume every model interprets that flag alike.

10 November adds static32K controls on Strata0.1.59. A1GiB native resident
working-set cap permits short Flash Q2 requests while applications stay open;
it does not mean the full model occupies1GiB or fits entirely in RAM. The
2,462token baseline reuses2,457tokens on an identical repeat, but none after
a middle edit. Context capacity, cache reuse and successful task recall remain
different measurements. Host-KV and quantized-KV controls are still pending.
See [current timing evidence](../reports/2026-11-10-flash-tuning.json).

New Gemma12 measurements show why KV estimates must be architecture-specific:
32Kq8 allocates484.50MiB (272global+212.5sliding-window), initially147.69MiB
onCPU/336.81MiB onGPU. Explicit no-KV-offload moves all484.50MiB toCPU and
raises measured minimum freeVRAM725to1078MiB in the32GPU controls. Moving two
additional layers toGPU then leaves837MiB. All are normal-stop diagnostics;
none proves long-history recall. The fixed3GiB native resident cap is a
physical working-set bound, not total memory usage or an automatically growing
context. Available RAM still ranges around9.5-10.3GiB at the measured minima,
and private process commit is around6GiB; these counters overlap and must not
be added to CUDA buffer totals as if each were independent allocation.
See [Gemma configuration and results](tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md).

**9 November restart update:** Flash-Next Q2 / Strata 0.1.50's 64K
GPU-KV growth trial ended in a confirmed 0x116 NVIDIA timeout-recovery crash
at 10:10:57 IST. Its 8K/17K fact answers and allocation growth are observations;
the interrupted 33K case and unrun shrink/private audit have no score. The exact
configuration is quarantined, no engine is running, and production remains off.
See the [incident and configuration](../reports/2026-11-09-flash-q2-gpu-restart.md).
This records workload association, not a proven parameter-level cause.

9November FlashQ2 capacity check: no orphan inference engine was present
before the static launch; applications stayed open. The native engine peaks
at its4GiB resident cap and about5.24GiB dedicated GPU allocation. These are
not exclusive additions to total RAM: Windows shared GPU memory, mapped
file pages, commit and process working sets overlap in different ways.
Device-free VRAM fell to1294MiB while the engine printed3947MiB; the external
device measurement governs the guard. After normal cleanup the snapshot
shows15.74GiB available RAM, but changing desktop activity prevents assigning
the full before/after delta exclusively to the model.

The interrupted follow-up native KV-growth test used 64K maximum, 16K
initial allocation and 8K steps. Its native log records 16,384 cells / about
0.23 GiB initially, then 24,576 / 0.33 GiB for the 17K input and 40,960 /
0.52 GiB for the 33K input. Those increases give up 74 and then 146 expert
cache slots, leaving 292 of the original 512 slots. The completed 8K and
17K visible answers contain all five requested facts; the 33K answer and shrink
event are unavailable after the system crash. No normal-cleanup assessment exists.

This is **GPU** virtual-memory growth, not the earlier host-KV streaming
profile and not proof that llama.cpp dynamically grows its reserved CPU KV.
All four inputs independently include their source facts; they do not test
remembering an omitted earlier chat. The native source also permits fresh
VRAM allocations after the expert cache reaches its floor. Therefore a
configured context maximum is not a guarantee of constant total GPU use.

## 9 November: cache capacity, live context and correctness

The completed Flint Q3XL72K private audit reached42,290input tokens and
4,368generated tokens in its last turn. All8continuations reused the full
available previous prefix. Yet the final answer scored25/36 and failed two
code behavior groups. Actual retained computation is not proof of correct
instruction application. [Reviewed receipt](../reports/2026-11-09-flint-q3xl-private72k.json).

Its primary GPU KV allocation was1071MiB global attention plus27.890625MiB
sliding-window KV, allocated for the configured capacity. The1GiB process
resident cap and18.495GB weight file measure different things. The separate
expert-cache budget256MiB produced243.08MiB actual cache; the new1536MiB
performance control allocates1531.97MiB. Neither is chat KV.

`--cache-ram 0` disables the additional server prompt-cache store; it does
not disable an active slot's KV prefix reuse. The fixed-prefix control reuses
1894tokens with that flag, while a middle edit forces a full re-prefill when
sliding-window checkpoints cannot rewind to the changed region. Keep active
context, checkpoint rollback and the additional prompt cache separate.
[Performance evidence](../reports/2026-11-09-flint-prefill-controls.json).

Increasing RAM residency or GPU cache is being measured separately from
context capacity and answer quality. No universal bytes-per-token formula,
"use all VRAM" rule, or unlimited-memory promise follows from these figures.

The new short2K/windowed control confirms29.75MiB global plus27.89MiB
sliding-window KV. Its otherwise matched b64/u64/cache1536/resident3 cold
request takes191.922s, versus191.937s in the72K-capacity control. In this
small single-pair observation, reserving a larger context costs more KV
storage without a measurable cold-request timing difference. It does not
mean actually processing72Kinput is cheap, or establish long-context recall.
The matched2K full-storage control completes with29.75+74.38MiB KV.
After a middle edit it reuses962tokens and processes933new ones, versus
zero reused/1895new in the windowed control; wall time falls145.562→95.562s.
Both runs stop normally. All three short output texts differ, and cold/repeat
generation slows, so this is a measured reuse/memory tradeoff rather than
an output-equivalent optimization or recall score. Full storage retains
computed KV for rollback; it does not extend Flint's trained attention window.

Scaling that same measured geometry to72K gives a useful **capacity estimate**:
full storage for the35sliding-window layers would be2677.5MiB, versus27.890625MiB
in the current windowed allocation. Together with1071MiB global KV, this is
3748.5MiB total, an increase of2649.609375MiB (about2.59GiB). The active native
audit has roughly2125MiB device memory free, with a400MiB stop reserve, so this
cannot be added to its unchanged GPU profile. This is arithmetic from the logged
head geometry, not a72K full-storage load test. Moving KV to RAM or reducing the
expert cache would change placement/performance and needs a separate qualified
trial. Append-only tool continuations already reuse their full prefix in the
current audit through turn05; the demonstrated short-fixture benefit concerns
rollback after an earlier edit. The later observation below adds a real
partial-reuse case without qualifying a 72K full-storage configuration.

At 07:55 IST the native audit reaches its first partial-reuse continuation.
Turn05 completes 6,908 generated tokens in 1,674.579 seconds, then requests two
source rereads. For the next 46,388-token input, the server restores a checkpoint
and reuses 38,371 tokens, leaving 8,017 to process. The preceding available
sequence was 45,283 tokens. This is partial replay, not a lost whole history.
The logged checkpoint-test value 42,991 is a sliding-window threshold, **not**
the common-prefix length. The precise prompt/token divergence is not yet
established, and the whole 6,912-token difference cannot be labelled avoidable
overhead. No quality score or completed turn06 latency exists at this
checkpoint. [Interim receipt](../reports/2026-11-09-flint-native-rollback-observation.json).
Inspection of saved JSON confirms that all 17 prior messages, the captured
assistant fields and other request parameters were unchanged. Only the new
assistant turn and two tool results were appended. This rules out a collector
rewrite of those earlier messages, but parsed API fields are not a record of
every raw generated token. Exact template/token round-trip identity remains
unproven; do not label this an observed loss of earlier files or reasoning.

A separate passive observation at07:23:20–35IST during native-audit prefill
measures E: reads of142.2–159.9MiB/s, average read latency0.114–0.134ms and
instantaneous disk queue length0–1. The process reports288,288faults/s but
zero ordinary IOReadBytes/s in its separate sample. These are not conflicting
measurements: the counters cover different activity and scopes. A mapped page
can fault without a new disk read; a hard fault can read the mapped backing
file. [Microsoft's working-set description](https://learn.microsoft.com/en-us/windows/win32/memory/working-set)
explains the distinction. Neither process faults times4096 nor the zero ordinary
I/O counter is a valid measurement of model disk bandwidth. Whole-drive reads
also include other processes. This short sample does not establish SSD
saturation. [Observation receipt](../reports/2026-11-09-flint-paging-observation.json).
The subsequent 3 / 6 / 3 GiB residency control completed with that same short
workload. Cached replies took 5.297 / 3.500 / 5.391 seconds; cold requests took
123.016 / 117.203 / 113.735 seconds. The repeat benefit is measurable in this
sequence, but the cold benefit is smaller than baseline drift. The quality
follow-up retains 3 GiB; more residency has no demonstrated accuracy benefit.

## 3 November: GPU placement also spends commit

Saved telemetry shows several CUDA-buffer allocation phases on this WDDM host
raising Windows commit by roughly their device-buffer size. This is measured
behavior, not a universal identity for every allocation. Ordinary file-backed
mapped weights differ from private commit; runtime and staging still cost
commit. The two commit-floor stops examined were triggered by desktop
growth after loading. The auto-managed page file, now 46.4 GiB, grows late and
in small steps. Admission gates must count GPU buffers as commit; see
[VRAM allocations also consume Windows commit](#vram-allocations-also-consume-windows-commit).
Isolated grading in WSL also costs commit, and the audited 20-21 October runs
add file-arena, placement, guard-branch and paging observations; see
[3 November: grading and audit observations](#3-november-grading-and-audit-observations).

## 27 October: what the current experiments establish

The retained production choice is still QwenQ4/128K CPUq8, but it is stopped
during this campaign; older64K recommendations below are dated evidence,
not the current production configuration. No new editor validation is implied.

FlintQ3XL B reserves503.89MiB GPUq8 KV at32K (476global+27.89sliding-window).
A live snapshot reaches10841retained tokens without resizing those buffers.
The runtime's slot field includes generated tokens; its cumulative cached-token
metric is not occupancy. Four bounded context checkpoints are separate.
The120-record workflow later passes8/8 in3380.750seconds, but that does not
establish50K/128K recall. Router/TS exhaust16K output while total tokens remain
under18K; those failures are not a full context window or observed code bugs.
[Occupancy](../reports/2026-10-27-flint-context-occupancy.json),
[completed collection](../reports/2026-10-27-flint-q3xl-file-workflows.json).

The actual older private Flint audit reached41305input tokens and51041total.
A32K public calibration therefore cannot qualify the complete private audit.
The prepared72K profile reserves room for its24K answer allowance and disables
context shifting. It has not loaded yet; subsequent tool growth can still
exhaust even that capacity. [Sizing evidence](../reports/2026-10-27-private-context-sizing.json).

Gemma's new128K history trial did run: it stopped at0.928GiB available commit
during input processing, with no final answer or new hardware event. Physical
RAM and GPU headroom remained above their floors. Increasing only the context
setting did not produce a completed recall test.
[Interruption](../reports/2026-10-26-gemma128-history-resource-stop.json).

Strata's dynamic KV-growth eligibility differs between bounded expert copies
and plain mapping; see the [native-source qualification](tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md#native-kv-growth-qualification).
Neither has a new local growth measurement. Static host KV can retain increasing occupied context even when allocated
bytes stay constant. Neither placement nor allocation automatically delivers
instruction files, prevents client pruning, or persists state after unloading.

## 26 October apps-open observations

Before the new article-driven trials, no llama/Strata engine was loaded and
Ollama listed no models. Windows still had only about12GiB available RAM.
Available memory already includes reclaimable standby pages; the separately
reported standby total is not another pool to add. A stopped engine can leave
reclaimable weight pages cached, without retaining a live model process.
Installed64GiB RAM plus10GiB VRAM cannot be treated as74GiB available for one
allocation while the desktop is using both. See the
[article and memory investigation](../research/reviews/2026-10-26-qwen-articles.md).

Gemma26's CPU28/64K GPUq8 profile again measures680.00MiB global plus132.81MiB
sliding-window KV. Its mapped model span is12868.41MiB, while process physical
residency is separately limited to4or6GiB. The unchanged first two coding
answers finish28-29% sooner at6GiB, with identical delivered text; desktop
load and file-cache state remain confounds. A larger resident allowance can
help paging overhead, but does not improve the precision of the model or
remove bugs in an identical answer. A short sample has many process faults
and zero hard page reads; faults alone do not prove SSD bottlenecks.
[Matched output/timing pairs](../reports/2026-10-26-gemma-residency-pair.json).

These new short coding requests do not establish additional long-context
recall. The separately frozen128K larger-history trial later resource-stops,
as recorded above. Both phases and changed-file recovery must complete before
its context setting can be credited as useful retention.

## Measured capacity versus occupied tokens

The client and its tools decide which file contents reach the model. The
model's weights, including Flash-Next's n-gram dictionary, are a separate
resource from the state computed for that prompt:

```mermaid
flowchart LR
    F[Instruction and source files] --> C[Client selection and file tools]
    H[Saved chat history] --> C
    C --> P[Prompt tokens]
    P --> I[Inference]
    W[Model weights and optional n-gram dictionary] --> I
    I --> K[Attention KV and recurrent state]
    K --> I
    I --> A[Answer and tool requests]
    A --> C
```

CPU/GPU placement controls where weights and state are stored or computed.
It does not select the right files for the client. A changed file must reach
the next prompt through a new read or updated attachment. After unloading,
the client must send the necessary history again; a large context setting
alone does not supply it. Persistent session features require separate
verification of what was saved, restored and refreshed.

The [16 October growth experiment](../reports/2026-10-16-context-growth.json)
distinguishes **configured capacity**, **occupied token cells** and **process
memory**. With 64K CPU q8 KV, the runtime reserves 680 MiB at load. Increasing input
from 1,995 to 59,955 tokens left this reservation unchanged and post-answer process
RAM near 17.88–17.89 GiB. All five requested source facts passed; the subsequent
changed-file/history answer also passed and reused 59,951 cached input tokens.

Increasing the server setting to 128K reserves 1360 MiB CPU KV at load. Recurrent
state remains 62.81 MiB, while GPU compute buffers increase 273→507 MiB. Thus
occupied context grows without a corresponding linear rise in the process
graph, but a larger configured capacity can increase multiple allocations.
At 119,943 input tokens, all-CPU KV completed in 733.063 seconds and default
mixed CPU/GPU placement in 610.016 seconds. Both recovered all five facts, but
both added a Markdown fence against the plain-JSON instruction. Updated-file
history follow-ups passed; omitting history returned UNKNOWN. These synthetic
inline probes do not certify autonomous retrieval of repository instructions.

The 128K CPU run used 18.580 GiB resident RAM and 5.104 GiB dedicated VRAM;
mixed placement used 17.477 and 6.199 GiB respectively. Private committed bytes
stayed near 24.15 GiB in both. These counters overlap different resources and
must not be added as three independent physical allocations. The GPU run left
775 MiB device VRAM free and about 1.76 GiB available commit at the reported
post-answer snapshot. Keep 64K as the working default until a larger profile
earns its place through actual workload tests.

The launcher also supports an optional `stop_min_commit_available_gib` guard.
Physical availability and Windows commit headroom are distinct constraints.
Experimental mmap profiles may set `working_set_limit_gib` to bound only the
owned server's resident pages. This is neither a commit limit nor extra memory;
it may cause page faults and slower inference. Actual guard/limit receipts are
saved beside each run. The existing working profile is unchanged.

With `working_set_reserve_gib`, the resolved cap is the smaller of the explicit
limit and currently available physical RAM minus that reserve. The new larger-model
initial trials reserve 5 GiB at preflight; the revised 80B profile reserves
7 GiB and additionally caps resident RAM at 14 GiB. These limits allow use of
more RAM only when it is actually available;
they do not assume that every process may consume the machine's full 64 GB.
The guard continues monitoring afterward because other applications can grow.

| Concept | Changes | Does not guarantee |
|---|---|---|
| Weight quantization | Stored parameter precision and footprint | Correct syntax or reasoning at Q6/Q8; automatic failure at 3-bit |
| KV/state precision | Representation of cached attention/recurrent state | Perfect recall of every file |
| Layer/expert placement | Which device stores and computes model components | A universal safe number of GPU layers |
| Context length | Maximum token workspace exposed to a request/slot | Permanent history or automatic instruction-file loading |
| Prompt/slot cache | Reuse of eligible computation/state | A durable searchable repository memory |
| GPU expert cache | Copies of CPU-resident experts cached in VRAM | Removal of the original CPU weights |

The Windows monitor also records **commit limit and available commit** through
`GlobalMemoryStatusEx`. These values can reflect a tighter limit on the calling
process; they are not a separate measurement of system-wide commit when such a
limit applies. See [Microsoft's field definitions](https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/ns-sysinfoapi-memorystatusex).
Commit
is a separate allocation constraint from physical RAM and GPU VRAM; a machine
can have free physical memory while much of its commit allowance is reserved.
The later unexpected-shutdown heartbeat reported 92.1% commit, but did not
establish that commit exhaustion caused the failure. The new telemetry improves
future diagnosis; it is not evidence that the restart was fixed. WDDM shared
GPU memory overlaps system RAM and must not be added as independent capacity.
3 November: dedicated VRAM allocations draw on the same commit; see
[VRAM allocations also consume Windows commit](#vram-allocations-also-consume-windows-commit).

The actual Qwen3.6 32K diagnostic allocated **340 MiB attention KV** plus
**62.81 MiB recurrent state**. KV split was 68 MiB CPU / 272 MiB GPU. A simple
doubling gives 680 MiB attention KV at 64K; state does not necessarily scale
the same way. A generic claim that every model needs 16 GB KV at 32K is wrong.
Architecture, layers, heads, dimensions, precision, slots and backend all matter.

For this Qwen architecture at64K, the pinned block layouts imply attention
payloads of1280MiB f16,680MiB q8_0 and360MiB q4_0. Quantized blocks also store a
scale, so q4 is not exactly half the q8 bytes: its calculated saving is320MiB.
Only q8 is measured in the current context sweep; the q4 figure is not a load,
compatibility or recall-quality result. Additional state/workspaces are separate.
[Source and calculation](../research/reviews/2026-10-14-gemini.md#16-october-measured-context-allocation-and-retention).

The selected configuration2.0 now confirms the64K allocation directly:
**680MiB attention KV =136MiB CPU +544MiB GPU**, with **62.81MiB recurrent
state =18.84MiB CPU +43.97MiB GPU**. Model buffers are4383.13MiB GPU and
16715.52MiB host; compute buffers273MiB GPU and22.36MiB host. Readiness uses
about17.0GiB processRAM/5.38GiB dedicatedVRAM; the finalist suite peaks at
18.09GiB processRAM. These are measured components, not numbers to add to an
already measured process total. Partial CPU/GPU state placement follows the
30GPU-layer profile; it does not use an all-RAM-KV flag.

In the pinned runtime, `--no-kv-offload` requests host-side KV. GPU offload flags
do not mean "put KV in RAM." Moving this relatively small cache to RAM could
recover some VRAM but uses more host memory and may slow attention. It cannot
solve dense CPU matrix multiplication or a host-RAM shortage. The new dense
Gemma 31B trial **did measure RAM KV**: 1211 MiB q8 cache at 16K, about 5.98 GiB
dedicated process VRAM, peak sampled process RAM 14.57 GiB, and 0.95 generation
tok/s before its five-minute calibration deadline. The GPU-KV attempt stopped
at its VRAM guard, so this is not a completed A/B measurement of the cache move's
speed penalty. [Trial evidence](../reports/2026-10-15-campaign.md).

The later **Qwen Q4 RAM-KV** probe also completed: 680 MiB attention KV and
62.81 MiB recurrent state on CPU, 2.43 GiB dedicated process VRAM, 21.04 GiB peak
sampled process RAM. Generation was about 13 tok/s; the coding/history prompts
took 408/242 seconds and passed their code/recall checks. The 1536 MiB expert-cache
GPU-KV profile generated about 38-39 tok/s but used 4.76 GiB dedicated VRAM and
20.34 GiB peak process RAM. The two profiles also differ in expert caching, so
this is a practical option comparison, not an isolated universal KV penalty.
For this architecture, keeping KV/state on GPU is currently preferable when it
fits. The expert cache still keeps the original host weights and does not make
context permanent.

`--gpu-layers all --cpu-moe` completed the measured Qwen placement experiment:
offload eligible non-expert computation while keeping routed experts on CPU.
It may increase host memory
because experts previously on GPU move back to RAM. Shared experts, embeddings,
output tensors and compute buffers must be checked from actual loader logs.
Do not label all layers equally sized or reuse a 28-layer limit across families.
See [pinned flag definitions](https://github.com/ggml-org/llama.cpp/blob/b2f036c0f138414dedc987446f1d9d802f920275/common/arg.cpp).

The measured Gemma 26B balanced profile keeps experts from 24 blocks in RAM and
the final six on GPU. At 32K its active q8 KV is only **473 MiB on the GPU**,
while readiness dedicated process VRAM is **4.97 GiB**. Model host buffers are
10379 MiB; total resident RAM also includes runtime overhead and context
checkpoints. These figures are specific to this artifact and placement.
At 64K with the same placement, the measured cache is **813 MiB**: 680 MiB
global plus 133 MiB sliding-window, all on GPU. Readiness dedicated VRAM is
**5.31 GiB**. Doubling context did not double every cache component; recall
quality is being tested separately from successful allocation.

The pinned Gemma header has 25 sliding-window and five global-attention blocks.
Use those actual arrays and measured padded allocation, rather than the external
research's incorrect 26/four split, when estimating a larger context.

GLM-4.7-Flash's measured 32K MLA cache is **898.88 MiB**, reported as
K q8_0 = 898.88 MiB and V q8_0 = 0.00 MiB. MLA uses shared latent storage;
the zero separate V allocation is not evidence that the conversation was
discarded. Its first Q4 balanced load uses about 4.90 GiB dedicated process
VRAM and 13.40 GiB sampled process RAM. Do not apply the Gemma or Qwen cache
formula to this architecture, or add a second assumed value cache to the log.

Kimi Linear demonstrates a compatibility limit as well as different sizing.
The pinned runtime rejects q8 V because its value-head dimension72 is not
divisible by block32, then rejects differing K/V types. Matching f16 loads at
32K with **252 MiB KV**, **42.81 MiB recurrent state** and **949.13 MiB GPU
compute buffers**. Readiness dedicated VRAM is7.09GiB and peak process RAM
23.24GiB. Its510MiB minimum freeVRAM is too narrow to reuse that placement at
64K without a separate capacity adjustment/test. Quantized KV is not a
universally supported requirement, and active KV alone is not total memory.

Qwen3-Coder 30B at the same 32K context uses **1632 MiB q8 KV**: 816 MiB each
for K and V. Its measured balanced placement uses 5.80 GiB dedicated process
VRAM and a peak sampled 13.28 GiB process working set. A separate tokenizer
measurement finds **27,488 tokens** in the 15 actual instruction-source files
alone, excluding wrappers, tool declarations, chat history and the answer.
This supports the planned 64K private audit; it does not imply every task should
load every instruction file or that all those sources were delivered in a run.

The16October dense Gemma31 follow-up now measures **3251.25MiB CPU q8 KV at
64K**:2720MiB global plus531.25MiB sliding-window cache. Readiness dedicated
VRAM is5.648GiB; an early native-thinking snapshot has17.202GiB process RAM.
The GPU workspace alone is797.63MiB, illustrating why the old16K memory
estimate cannot be carried over unchanged. These are loading/early-run figures;
the completed public suite peaks at17.202GiB residentRAM. The private audit
peaks at19.218GiB before a documented reduction to17.202GiB and finishes normally.
[Measured dense setup](../reports/2026-10-16-gemma31.json).

`--cache-ram 0` does not disable every reuse buffer. This runtime separately
defaults to **32 context checkpoints per slot** (`--ctx-checkpoints`). The earlier
Gemma26 logs show individual full sliding-window checkpoints of about106MiB, in host
memory. Do not call that additional allocation permanent chat memory, or assume
the active attention KV figure describes the whole process. Fewer checkpoints
can change cache reuse and prefill work. Kimi uses four in the completed32K
suite, but there is no isolated checkpoint-count A/B result.

The16October Gemma31 run retains one checkpoint. Its logged serialized size
grows from3.322MiB to425.013MiB as the occupied prompt fills the sliding window,
while the active3251.25MiB KV allocation stays reserved. Old checkpoints are
replaced at the configured one-checkpoint limit. Thus some context-related
memory can grow with occupancy even though the primary KV buffers are fixed;
neither number alone is total process RAM.

The 17 October Qwen Q6 private run provides a different measured pattern:
serialized recurrent checkpoints are 62.813 MiB each when their recorded
token counts are 423, 2,193 and 14,911. The configured maximum is four, and the log
records replacement of older checkpoints. Active attention KV remains a
separate 680 MiB GPU allocation. A checkpoint count can change context-related
storage without growing the primary attention buffer; do not attribute the
entire process-memory change to those checkpoints or add them again to an
already measured process total.

Cache allocation also does not guarantee reuse. In the dense Gemma history
follow-up, the server explicitly reset cached tokens to zero and reprocessed
the prompt because its retained sliding-window checkpoint could not restore
the changed prefix. Actual template/tokenizer probes show why the default
`preserve_thinking=false` matters here: only137 leading tokens remain identical
between requests. Setting true retains10,021 identical leading tokens, adding
341 tokens to the follow-up. Counts exclude the automatically added BOS token.
The true setting has only been rendered/tokenized, not timed or quality-tested;
it is a concrete optimization hypothesis, not a measured speed improvement.
Both settings retain the source facts in the prompt. This is different from
forgetting files or running out of the configured64K capacity.

Context remains useful only when the client actually sends the relevant files,
instructions and history. A CLAUDE import, a Copilot instruction rule and an
ordinary Markdown link have different loading behavior. The benchmark records
exact source delivery and successful reads. Opening a file tab is not proof its
contents reached the model. Editing a file requires a fresh read to avoid stale
answers. The separate `context-v1` scenarios now test changed-file re-reading
and earlier ledger facts; core `router-v1` does not. The larger case contains
43,228 Gemma ledger tokens before chat overhead. Its 64K follow-up recovered all
six final facts and the correct record count at a largest input of 52,231 tokens,
in 631.563 seconds. That is a two-phase long-document result, not an arbitrary
many-turn coding-session guarantee. Long-term project knowledge belongs in
versioned notes plus retrieval.

Native Qwen3.6 thinking on/off differs from llama.cpp's `reasoning_budget_tokens`.
The latter was locally verified as a ceiling of 0/512/2048 tokens; it is not a
trained "xhigh" level. A longer budget can improve a case and still miss files.
Always count prefill, thinking, tool rounds and final text toward the deadline.
In the matched private audit, removing the2048 ceiling produced the exact same
answer and file-read sequence: delivered reasoning was only26-172tokens per
turn in either run. The ceiling was not reached. Raising it cannot by itself
force more reasoning; [the measured comparison](../reports/2026-10-15-campaign.md#qwen-private-reasoning-ceiling-identical-output)
retains the same25/36 score and errors.

Windows mmap has another distinction: virtual mapped size, resident process
working set and system-cached prefetched pages are different counters.
Microsoft documents that
[prefetched pages initially sit outside the process working set](https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-prefetchvirtualmemory).
Large prefetch ranges can still create system memory pressure. The16October
80B load demonstrated why limiting only process residency is insufficient:
its stock mapping attempt exhausted free memory before inference. An isolated
initial-prefetch opt-out subsequently loaded and began inference within the
same resource floors; see the [experiment](../experiments/llama-mmap-prefetch/README.md).
That trades startup pressure for demand paging. It does not turn a45GiB weight
file into a17GiB resident model or make storage as fast as RAM.

## Where the 64 GB goes with apps open

These are separate views of memory, not numbers to add together. At 19:51:50 IST
on 16 October, while the dense Gemma audit was generating:

| Counter | Observed value | Meaning |
|---|---:|---|
| Physical RAM usable by Windows | 63.91 GiB | Installed capacity after hardware reservations |
| Physical RAM available | 5.62 GiB | Headroom for Windows, apps and inference |
| Gemma process working set | 17.20 GiB | Resident process pages, including mapped weights and runtime buffers |
| Gemma private committed bytes | 10.02 GiB | A commitment counter; overlaps resident memory and is not extra RAM |
| Edge process working sets, summed | 7.97 GiB | Approximate browser footprint; shared pages can be counted more than once |
| VS Code process working sets, summed | 7.26 GiB | Approximate editor footprint, with the same shared-page caveat |
| WebView process working sets, summed | 1.59 GiB | Other embedded browser processes |
| Existing pagefile usage | 3.92 GiB | Storage backing, not additional physical RAM |

Windows therefore had about 58.29 GiB of physical memory unavailable for new
allocations in this snapshot. The process figures are not an exact partition of
that total: Windows, other applications, shared mappings and caches also consume
memory. The server's fixed 3.175 GiB active CPU KV allocation is already included
in its process footprint. Filling more tokens does not add that allocation a
second time. The owned server's resident cap was reduced during the private
audit; the intervention and unchanged commit counter are recorded separately in
[the dense result](../reports/2026-10-16-gemma31.json).

3 November addendum: the Gemma private committed bytes row is a commitment
counter, not extra RAM. About 5.41 GiB of its 10.02 GiB is charged for CUDA0
buffers (4745.60 MiB model + 797.63 MiB compute) and 3.18 GiB for CPU KV (log
of `gemma31-publisher64-private`, `server-20261016-181848`; `PrivateUsage`
10.020 GiB at 19:51:50). See
[VRAM allocations also consume Windows commit](#vram-allocations-also-consume-windows-commit).

## Dense placement follow-up

At 32K capacity, Gemma31 reserves 1,360 MiB global plus 531.25 MiB sliding-window
q8 KV. A completed pair keeps that cache on CPU while changing weight placement:
all FFNs on CPU versus 14 complete repeating blocks plus output on GPU.
Short-answer generation rises from 1.18 to 1.56 tokens/s, but an 8,115-token
request stays about 7.7 minutes. Cache and weight locations are separate controls.

A third arm moves 408 + 116.88 MiB of KV onto GPU without changing weight
placement. Its 2,060-token request takes 146.109s versus 146.047s with CPU KV,
using 5.906 GiB dedicated process VRAM. The 8K attempt stops during prefill when
free device VRAM falls to 394 MiB; that answer is unscored. The additional consumer
is not identified by the available counters. GPU cache is therefore conditional
on measured benefit and headroom, not automatically preferable for every
architecture and placement. The completed CPU pair also returns UNKNOWN when
history is omitted; neither RAM nor VRAM cache supplies persistent cross-request
knowledge by itself. [Requests, buffers and outcomes](../reports/2026-10-16-dense-placement.json).

## GPU counter limits

Per-process WDDM dedicated/shared counters are supporting measurements, not a
partition of physical VRAM. Cross-process graphics surfaces can appear against
several processes, so summing them double-counts memory. Microsoft also documents
incorrect GPU-process counters on affected Windows10 systems; that article does
not by itself diagnose this Windows11 host. Use loader buffers, device-wide free
VRAM and timestamped process trends together.
[Microsoft counter explanation](https://devblogs.microsoft.com/directx/gpus-in-the-task-manager/),
[documented counter issue](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/gpu-process-memory-counters-report-wrong-value).

Before either Q4/Q6 arm, a read-only observer adds per-process GPU samples to
the existing30-second system observations. Its first collection takes2.437s;
it then waits30seconds. A desktop-process counter is already larger than the
contemporaneous device-used total, so this cannot establish exclusive ownership
of every byte. No monitoring floor is changed, and no retrospective cause is
assigned to the dense GPU-cache stop.

## VRAM allocations also consume Windows commit

Recomputed on 3 November 2026 from saved 16–27 October telemetry, plus
read-only system queries that day. No engine or allocation probe was started
for this section. Receipts and scripts are in the ignored
`local-data/2026-11-03-wddm-commit/` folder.

On this Windows 11 host the RTX 3080 runs under the WDDM driver model (NVIDIA
drivers 617.42 and 621.01). The examined CUDA allocation phases raise process
and system commit by roughly their device-buffer size, while working set rises
far less. Budget both VRAM and commit, then measure the actual allocation
phases. Do not assume every future byte placed on the GPU has a fixed charge.
The server's private commit is consequently not a measure of resident host
RAM. Microsoft documents the general
mechanism, but no Microsoft or NVIDIA page found says when, to which process or
at what ratio a CUDA allocation is charged. The 1:1 charge is an **empirical
observation** on this host, consistent with independent third-party reports.

Counters used below:

- System commit used is `commit_limit_gib − commit_available_gib`, from the
  launcher's `GlobalMemoryStatusEx` call.
- The historical device counter is nvidia-smi total minus free, across all
  processes. More precisely this is unavailable device memory: it includes
  driver-reserved memory and is not exactly nvidia-smi's `memory.used` field.
  A9Nov live query gives total10240/reserved187/used6663/free3391MiB (rounded).
  Retain the original calculations; name the counter correctly. Free-memory
  admission and stop floors continue to use the actual `memory.free` value.
- Server commit is `process_private_gib`, the `PrivateUsage` that Microsoft
  defines as the process commit charge.

Samples are about 1.08 s apart, and nvidia-smi and the process counters are
not read at the same instant.

**Allocation step.** Run `server-20261021-113320` (21 October): Qwen3.6 IQ4_XS,
`--n-cpu-moe 34`, 64K q8 GPU KV, mmap.

- The 1.08 s sample containing the `CUDA0 model buffer = 4279.34 MiB`
  allocation shows device VRAM +4.220 GiB (4321 MiB), server commit
  +4.295 GiB (4398 MiB), system commit +4.378 GiB and working set +0.314 GiB.
- In the next 2.15 s the loader reads the mapped tensors to upload them:
  working set +3.695 GiB, server commit +0.000 GiB, system commit +0.023 GiB.
- KV (680 MiB), recurrent state (62.81 MiB) and compute (294 MiB) then add
  0.980 GiB of VRAM and 1.676 GiB of server commit. That step also contains
  warmup and runtime host allocations, so it is not a clean 1:1 test.
- After loading, server commit is 6.426 GiB: 5316.15 MiB of logged CUDA0
  buffers, 21.22 MiB of CUDA_Host buffers, and 1.214 GiB not attributed to any
  logged buffer.

**Replication.** The same first-step test was repeated over 67 saved mmap
`llama-server` loads from 16–27 October. They use four llama.cpp builds
(b11562-noprefetch-v1 ×58, b11838-noprefetch-v1 ×5, b11669 ×2,
prism-b10787 ×2) and 13 GGUF files of Qwen3.6, Qwen3-Coder-Next, Gemma 4,
Flint, LFM2.5 and Ternary Bonsai.

- In the first sample with at least 1 GiB of VRAM growth, server commit
  divided by VRAM growth has a median of 1.038 (IQR 1.029–1.072; 59 of 67
  within 0.95–1.15). That is the allocation plus a median 130 MiB, with a
  median working-set rise of 0.57 GiB.
- The eight outliers are sampling artifacts. Two recorded the commit one
  sample before nvidia-smi showed the VRAM, five caught only part of the VRAM
  growth, and one step began at process start.
- These are repeated loads, 24 of them the same Qwen3.6 Q4_K_M file, not 67
  independent conditions.
- After loading, server commit exceeds the logged CUDA0 and host buffers by a
  median of 1.31 GiB (IQR 1.23–1.38 GiB, 43 loads).

**Relocation control.** 16 October, Qwen3.6 Q4_K_M, 128K, `--load-mode none`.
The CPU-KV and GPU-KV runs hold identical non-mapped buffer totals of
23,067.77 MiB. The GPU run moves 1088 MiB of KV and 43.97 MiB of recurrent
state from CPU buffers to CUDA0. Median server commit is 24.023 GiB versus
24.012 GiB (maximum 24.278 versus 24.270). Moving 1.1 GiB between RAM and VRAM
left commit unchanged. That is why the two 128K runs above show nearly
identical private commit (about 24.15 GiB).

**Placement control.** 21 October, IQ4_XS `--n-cpu-moe` 37 → 34. Putting three
more expert blocks on the GPU grows the CUDA0 buffers from 4248.15 to
5316.15 MiB (+1.04 GiB) and shrinks `CPU_Mapped` from 15,162.08 to
13,907.57 MiB. Post-load server commit rises from 5.38–5.47 GiB to 6.43 GiB.
The device growth is charged; the mapped bytes moved off the CPU had never been
charged.

**Strata.** 21 October: Q4_K_M, 32K, an 18.23 GiB file-backed expert arena,
CUDA 13.3 libraries.

- Three allocation steps show VRAM +1.165, +1.340 and +1.948 GiB against system
  commit +1.552, +1.417 and +1.843 GiB (ratios 1.33, 1.06 and 0.95).
- From process start to the end of allocation, VRAM grows 5.154 GiB and commit
  7.126 GiB. About 72% of the startup commit (engine plus Python wrapper)
  therefore tracks VRAM.
- One step adds 1.057 GiB of commit for 0.117 GiB of VRAM, which is a host
  allocation.

This telemetry has no per-process commit counter, and engine RSS also rose
about 1 GiB in each of the first two steps. Strata therefore supports the
finding, in a different engine and CUDA version, but does not isolate it.

**File-backed control.** A 2 GiB read-write view of a data file, written in
full, moved system commit from 82.05 to 81.97 GiB (`commit_probe.py`,
21 October 12:05:52 IST; its output survives only in the session transcript).
Filling Strata's file-backed arena raised engine RSS by 13.66 GiB while system
commit fell 1.23 GiB. That run stopped on the 0.5 GiB free-RAM floor, not on
commit.

### Documentation and outside reports

- **Microsoft, WDDM backing stores.** "Every graphics allocation in the WDDM
  model has a backing store". A backing store is "a committed memory buffer
  that holds the contents of a graphics allocation when it's not resident in
  video memory"
  ([Sharing the Backing Store with KMD](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/sharing-backing-store-with-kmd)).
  Video memory segments are shared across applications and over-committed, and
  the video memory manager manages GPU page tables
  ([GPU virtual memory in WDDM 2.0](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/gpu-virtual-memory-in-wddm-2-0)).
  This explains why a GPU allocation needs commit. It does not say when the
  charge is taken, to which process, or that a CUDA buffer becomes a WDDM
  allocation of equal size.
- **Microsoft, commit accounting.** The commit limit is physical memory plus
  all page files. At the limit, "the system and processes might not get
  committed memory"
  ([Introduction to the page file](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/introduction-to-the-page-file)).
  Private and pagefile-backed memory count. A file mapping view does not count
  "unless the application asks for copy-on-write semantics"
  ([Russinovich, 2008](https://learn.microsoft.com/en-us/archive/blogs/markrussinovich/pushing-the-limits-of-windows-virtual-memory)),
  and `SEC_COMMIT` has no effect for data-file mappings
  ([CreateFileMapping](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createfilemappinga)).
  `PrivateUsage` is "The Commit Charge value in bytes for this process"
  ([PROCESS_MEMORY_COUNTERS_EX](https://learn.microsoft.com/en-us/windows/win32/api/psapi/ns-psapi-process_memory_counters_ex)).
- **NVIDIA.** Pinned host memory "reduces the amount of memory available to the
  system for paging"
  ([CUDA Runtime API 13.4](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__MEMORY.html)).
  No NVIDIA page found says that `cudaMalloc` under WDDM is charged to commit
  or needs page-file backing.
- **Third-party reports** (not vendor statements) describe the same effect:
  - In 2020 an NVIDIA forum user saw a 600 MB `cudaMalloc` raise Task Manager
    commit by "600MB or more" with no increase in physical memory
    ([thread](https://forums.developer.nvidia.com/t/cudamalloc-increase-the-commit-memory-in-win10/118351)).
  - An October 2026 report on RTX Spark (ARM64) measured a 64 MiB
    `cuMemAlloc` adding 64.125 MiB of `PrivateUsage` with a 16 KiB working
    set, and a ~1 GiB D3D12 heap using ~1 GiB of commit. NVIDIA had not
    replied
    ([thread](https://forums.developer.nvidia.com/t/rtx-spark-on-windows-cuda-allocations-consume-system-commit-even-with-96-gib-dedicated-gpu-memory/386453)).
  - A merged Unsloth change measured 5139 MiB of GPU buffers adding
    5467–6180 MiB of system commit under ROCm and Vulkan on an AMD APU
    ([PR 16046](https://github.com/unslothai/unsloth/pull/16046)).
  - A TyloQuant change budgets CUDA device memory against commit for the same
    reason ([PR 169](https://github.com/Tylogi/MFQ/pull/169)).

  The D3D12 and AMD results point to WDDM rather than to CUDA alone.

### What it means for placement

| Bytes | Commit | Resident RAM | Evidence |
|---|---|---|---|
| CUDA0 buffers: weights, KV, recurrent state, compute | About their size | ~0 | 67-load first steps; relocation control |
| mmap'd CPU weights (`CPU_Mapped`, read-only view) | 0 | Touched pages only; discardable and re-read from the GGUF | IQ4 upload: working set +3.70 GiB, commit +0.02 GiB |
| Read-write file-backed arena (Strata `FILE_ARENA`) | 0 | Dirty pages until written back to the file | RSS +13.66 GiB, commit −1.23 GiB; RAM-floor stop |
| Pinned host buffers (`CUDA_Host`; Strata's default arena) | Their size | Their size, page-locked | 16,715.52 MiB `CUDA_Host` weights (16 Oct) |
| Pageable private memory (CPU KV, `malloc` arena) | Their size | Touched pages; pageable | Relocation control |
| llama.cpp CUDA runtime outside logged buffers | 1.2–1.5 GiB | Not separated | 43 loads; 16 Oct pair about 1.5 GiB |

GPU expert placement is paid twice, in VRAM and in commit.

- Moving expert blocks from `CPU_Mapped` to the GPU returns no commit. The RAM
  it frees is reclaimable file cache.
- A GPU expert cache is also a CUDA allocation, so it should be charged the
  same way. This was not measured in isolation.
- KV costs the same commit in VRAM as in RAM, so where to put it is a decision
  about VRAM, RAM and speed.
- Long-lived host copies are the expensive case. The old non-mapped Q4
  launcher held about 24 GiB: 16.32 GiB of pinned host weights, 4.78–5.88 GiB
  of CUDA0 buffers, host KV and runtime. Mapped Q4 and IQ4 profiles hold
  5.4–6.5 GiB, mostly charged for VRAM.
- Strata's default pinned arena would add the whole 18.23 GiB expert set to
  commit. Its file arena avoids that charge, and the untested read-only expert
  pack should avoid it by design.
- If VRAM were oversubscribed, the video memory manager could evict an
  allocation into its backing store. That would turn the commit into real RAM
  or page-file use. This is inferred from Microsoft's definition and was not
  observed; the lab's VRAM stop floors keep the server away from it.

### Admission gates and the 1.0 GiB floor

- **Predict server commit from the load plan.** After loading, server commit ≈
  ΣCUDA0 buffers + Σnon-mapped `CUDA_Host`/`CPU` buffers + about 1.3 GiB;
  `CPU_Mapped` adds nothing.
  - IQ4_XS moe34 needs 5.19 + 0.02 + 1.21 = 6.43 GiB, yet its profile's
    admission threshold was 4 GiB of available commit. The actual preflight
    had 11.95 GiB.
  - The Strata file-arena guard also used 4 GiB. Its load took 7.13 GiB of
    the 8.61 GiB available, and available commit bottomed at 1.476 GiB.
  - A sound gate is at least the predicted server commit, plus the 1.0 GiB
    floor, plus a desktop margin.
- **Bursts outrun the monitor.** The model-buffer allocation took 4.378 GiB of
  system commit within one 1.08 s sample. The running guard cannot take back a
  grant already made; only admission can prevent it.
- **Both commit-floor stops examined here came from other processes after
  loading.**
  - 21 October: system commit grew 5.119 GiB in the 17.2 s after loading;
    server commit grew 0.149 GiB.
  - 26 October, Gemma 128K: system commit grew 5.270 GiB versus 0.241 GiB for
    the server over 61 minutes. Server commit there was 4.731 GiB against
    3516.24 MiB of CUDA0 buffers.
  - The floor protects the owner's applications. The engine's GPU-charged
    commit stays until its buffers are freed or the process exits.
  - Desktop growth of about 5 GiB was seen both over 17 seconds and over an
    hour, so the margin should cover it.
- **The system-managed page file is a lagging safety valve, not capacity.**
  - Microsoft documents growth once commit reaches 90% of the limit. Yet the
    limit stayed at 89.910 GiB while commit reached 99.0% (21 October, 24 s).
    It also stayed at 106.326 GiB for 61 minutes while 793 of 794 samples were
    at or above 90% (26 October).
  - Growth was observed in steps of about 1–2 GiB when commit was close to the
    limit, and was later truncated, as Russinovich describes. On 24 October the
    limit gained 1.006 GiB at 01:02:39 with 1.282 GiB available, and was back
    to 91.910 GiB by 01:06:07.
  - Gates must keep using fresh `commit_available_gib`, never a peak or a
    historical limit.
- **Page-file history.**
  - 26.0 GiB in every 21 October run (commit limit minus RAM).
  - 28.0 GiB in 23–25 October records.
  - A persistent 42.4 GiB from 26 October 08:05. The growth happened after
    25 October 00:46; no lab telemetry covers that window, and the cause is
    not identified.
  - 46,499 MiB (45.4 GiB, limit 109.32 GiB) at about 18:55 IST on 3 November,
    then 47,530 MiB (46.4 GiB, limit 110.33 GiB) by 19:16.
  - Peak commit since the 23 October boot is 113.18 GiB, so the limit has
    briefly been at least that high.
  - Most of the page file is reservation: 9.65 GiB was in use at 19:16, and
    at most 12.0 GiB had been used since boot.
  - Microsoft caps growth at 3× RAM and at one eighth of the volume, about
    119 GiB on this 952 GiB C:. Growth also needs free disk space; C: had
    59.5 GiB free at 19:17.
- **3 November, 19:16 IST.** No `llama-server` or Strata process was running
  and Ollama had no model loaded. Commit was 105.10 of 110.33 GiB (5.23 GiB
  available), RAM available was 7.75 GiB and VRAM free was 6198 MiB. A mapped
  Qwen profile needs about 5.5–6.5 GiB of server commit, which would use all
  of the available commit before the floor or any margin is counted.

### Not established

A controlled `cudaMalloc`/`cudaFree` probe has not been run. Low commit
headroom and the owner's open applications ruled it out on 3 November. The
probe would record `PrivateUsage`, inspect new regions with `VirtualQuery`, and
check whether the charge is released on free or only at process exit. One
third-party report saw part of it persist after `cuMemFree`.

Also untested on this host:

- commit accounting for desktop D3D and browser GPU allocations
- the TCC compute-only driver model
- what triggered the persistent page-file growth of 25–26 October

## 3 November: grading and audit observations

### WSL isolated grading and the run C native stop

Grading in WSL is not free on this host. With apps open on 3 November, one cold
WSL2 boot for `scripts/run_isolated.py` cost about 1.8 GiB of available RAM and
2.2 GiB of commit: commit fell from 3.396 to 1.207 GiB, and the VM held
1.2-1.7 GiB until its idle shutdown about a minute later. Batch every reviewed
grading directory into one boot, gate on available commit as well as RAM, and
never overlap grading with an inference run.

Run C's native 32K stop (27 October 07:20:46 IST) came from outside the engine.
In the final 26 seconds available RAM fell from 5.015 to 2.265 GiB and commit
from 5.249 to 2.671 GiB, while the model process's 1 GiB working set and
3.667 GiB private commit stayed flat. The guard is doing its job; the trigger
was desktop growth these counters cannot attribute to a process.
[Receipt](../reports/2026-11-03-flint-runC-grades.json).

### 20-21 October memory observations (audited 3 November)

- **File-backed sections on Windows.** A file-backed expert arena on Windows
  (Strata `STRATA_Q36_FILE_ARENA`, 18.23 GiB) left available commit at
  1.48-2.72 GiB while it filled. However, engine memory rose to 15.98 GiB and
  free RAM fell from 12.93 to 0.364 GiB in 35.6 s, so the RAM floor stopped it
  before readiness. Avoiding commit charge does not avoid physical residency
  when a copy loop touches every page. A read-only mapped pack is built but
  unmeasured.
- **Moving expert blocks to the GPU.** For Qwen IQ4_XS, going from 37 to 34 CPU
  expert blocks moved 1,254.51 MiB of CPU-mapped weights and added
  1,142.00 MiB of CUDA weights. On that desktop the load still exhausted commit
  (0.903 GiB) within 24 s.
- **Guard stops can be telemetry failures.** A resource guard that treats a
  missing reading as a floor breach can stop a run on a telemetry failure. The
  21 October IQ3_S stop came from an nvidia-smi read error while 1,152 MiB or
  more VRAM remained free. Record which branch of the guard fired.
- **Low-memory throughput can fall sharply.** LFM2.5 recorded4.4-5.5tok/s
  with72,783page faults and2.67GiB median freeRAM, versus about23tok/s in
  later tasks with roughly6.3GiB free. This association does not prove that
  physical disk paging alone caused the slowdown: the fault count includes
  soft faults and the later task text differs. Preserve the deadline as
  incomplete/unscored; neither answer length nor SSD traffic is isolated.
- **Prism fork host memory.** The Prism fork held 9.6-9.8 GiB of private host
  memory throughout, even with every Bonsai PTQ1_0 layer on the GPU; CPU K/V
  accounts for only 2.1 GiB of that.

## Dhir CPU repacking and memory,3December2026

The matched short CPU4K/f16 coding runs show why weight-file size is not a
complete host-memory estimate. Q4 logs803.25MiB CPU_REPACK and peaks at1.351GiB
private memory; Q8 has no selected CPU_REPACK allocation line and peaks at
0.566GiB private memory despite its larger mapped file. Both allocate448MiB
CPU KV; sampled resident peaks are2.497/2.529GiB. These are allocation/process
observations, not exclusive physical ownership or proof that all desktop
memory changes came from the model.

Pinned source4e70a3aa maps`--no-repack` to disabling CPU extra buffer types
(`common/arg.cpp`, `common/common.cpp`, `src/llama-model.cpp`). A separate
Q4 profile keeps the same request/settings/gates and changes only this flag.
It remains unrun: another CPU layout/kernel may change speed and numerical
behavior, and removing a selected803.25MiB buffer does not establish an equal
net RSS reduction. See the [Dhir report](tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md)
for exact common-coding evidence and the planned control.

This finding cannot be counted again for Flint: its measured profiles already
use no-repack. Lowering its working-set residency cap also did not lower private
memory by the same amount. Keep weight mapping, repacking, expert caches,
allocated KV, occupied tokens, Windows commit and physical residency distinct.

## Qwen4 lookup rows during long-context prefill

HotRod's lookup row cache is a separate CPU allocation from attention KV.
The 98,332-token packet uses the same 5,056 unique lookup rows as the
49,123-token packet. With 32,768 cached rows, no set overflows on these
exact repeated inputs. Restoring all tokens before the middle edit would
still leave 49,256 input tokens to process. Track current slot positions,
restored prefix, row-cache counts, host commit, and KV allocation separately
on the same live run. [Lookup trace](../reports/2026-12-14-hotrod-qwen4-occupied-ple-trace.md)

## Bolt 74B Q8_0 screenshot inputs

The pinned CPU fit calculator attempted a **922.10 MiB** projector-weight
allocation before it could report an estimate. Both frozen screenshots
project to fewer than 1,024 image positions. In this exact runtime,
requesting a 1,024 image-token maximum skips the default clamp and keeps
the larger GGUF limit. Measure the real rendered input and GPU or CPU
projector allocation separately from text KV and recurrent state.
[Allocation evidence and 4K slot arithmetic](../reports/2026-12-14-bolt74-projector-fit-allocation-and-image-budget.md)

## Completed apps-open precision comparison

The mapped Q4 control peaks at16.384GiB resident RAM and6.213GiB private commit
in the public suite, leaving at least3.696GiB system RAM and1909MiB device VRAM
free. Its private audit scores31/36 in11m40s. Q6 peaks at17.778GiB resident and
7.077GiB private commit, with2.883GiB RAM and981MiB VRAM minimum headroom; it
scores28/36 in35m. These are different resident caps on a shared desktop, not
an exclusive total-memory partition or proof all weights fit physically.

Keep64K q8 GPU KV and native thinking. CPU KV is an option when VRAM is the
binding limit; it does not improve intelligence or guarantee persistent files.
The old non-mapped launcher can require about24GiB private commit. At the
closeout snapshot only18.4GiB commit was available before loading, so it was
not restarted. The mapped profile's guarded alternative is:

```powershell
python lab.py --data-dir E:\llm\lab-data run --profile qwen36-q4-noprefetch64-control --runtime-dir E:\llm\runtimes\b11562-noprefetch-v1 --model-path E:\llm\models\Qwen3.6-35B-A3B-UD-Q4_K_M.gguf --port 8081 --experimental --apply
```

The isolated runtime must be built/verified as documented in
[the runtime experiment](../experiments/llama-mmap-prefetch/README.md); do not
substitute stock binaries silently. The frozen profile intentionally retains
its original pre-test metadata. This command is an explicit lab start, not a
production-editor promotion; current editor aliases/settings remain unchanged.
It retains physical/commit/VRAM/temperature/WHEA guards and a resident cap based
on fresh headroom. See [the completed pair](../reports/2026-10-17-qwen-precision.json).
