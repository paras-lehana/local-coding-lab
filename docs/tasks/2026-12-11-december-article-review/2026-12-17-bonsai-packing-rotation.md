# 17 December Bonsai packing and storage plan

Prism publishes PTQ1_0, PQ2_0 and stock Q2_0 as storage and kernel choices
for the same ternary checkpoint. A larger file is therefore a deployment
comparison first. Compare exact file delivery and executable behavior on
this PC before assigning any quality difference to the packing.
[Primary publisher format and runtime notes](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#packings)

| Order | Condition | Question |
|---|---|---|
| 1 | Stock Q2_0 without a draft head | Can the verified upstream-compatible CPU package serve the same checkpoint with a complete artifact and ordinary launch? |
| 2 | Match the existing PTQ1_0 plain CPU profile | Hold source, sampling, slot, cache and deadline fixed. Compare cold greeting, 34 frozen TTL/LRU behaviors, the four-file merge and thread and residency stats. Keep different binaries visible in the comparison. |
| 3 | Prism PQ2_0 without MTP | Verify the available fork supports the exact quant and test the same inputs once disk and native admission permit. |
| 4 | Drafting and held-out file workflow | Compare native drafting after both base profiles qualify. Test ordered rule reads, the actual save and the subsequent changed rule. |
| 5 | Stock Q2_0 4K and 8K CPU F16 | Compare empty-slot reserved bytes with the same cold greeting, then a longer input and its exact repeat. Record real input tokens, reusable prefix, native prefill and resident/private sampling. |
| 6 | Stock Q2_0 partial CUDA | Qualify a stock-Q2 Hadamard-compatible CUDA binary and a short low-layer greeting first. Keep one slot, 4K F16 CPU KV and drafting off. Compare offloaded layers and actual VRAM allocation at the same prompt before adding context or raising GPU residency. The earlier Bonsai GPU30/Q8 incident profile stays quarantined. |

At the planning checkpoint E: had **14.79 GiB** free. The **7.15 GiB** stock
Q2_0 file needs **19.65 GiB** to transfer while retaining the lab's normal
reserve. Retire the inactive **6.71 GiB** Sarvam-M IQ2_XS file after verifying
its exact size, SHA-256, pinned restore range and report. Preserve all prior
results and pending tests. Restoring the same file for an unfinished test
requires its original revision and hash. The verified transfer and native
results will remain separate.
[Sarvam-M mode comparison](../../../reports/2026-12-17-sarvam-m-four-attachment-thinking-on.md)

The exact Sarvam-M retirement completed after a full hash check and a verified
restore read. E: free space rose from **14.79 GiB to 21.50 GiB**. The pinned
Bonsai transfer started under `E:/llm/models` after the previous owned Job and
the available Ollama model inventory were checked. The rest of Sarvam-M's
checklist remains deferred at its recorded restore revision.
[Exact retirement and restore receipt](../../../reports/2026-12-17-sarvam-m-retirement-for-bonsai-stockq2.json)

The stock file is `Ternary-Bonsai-2.5-27B-Q2_0.gguf`, 7,673,194,848 bytes,
SHA-256 `84496171ca79d4d33fb45612a2afd8303ec494baf916281023b7dc9cb3b3b9fa`.
The base PQ2_0 artifact is 7,253,354,848 bytes, SHA-256
`103a11c94324029d8bae3f8152f30bba414730064cfb77438f8589db72e1aa85`.
Both are pinned to publisher revision `28a7093cc25bc151cc2b284c5570f12ce343fdcf`.
[Pinned publisher files](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf)

The first native request is a deterministic, thinking-off greeting in one
4K CPU slot with F16 KV, memory mapping and drafting disabled. The 3.5 GiB
resident cap requires 7.5 GiB available RAM and 10.0 GiB available commit.
A 2.5 GiB cap requires 6.6 GiB available RAM and 9.5 GiB available commit.
Both start with at least 4 GiB of physical headroom above the resident cap.
Three consecutive samples must qualify. The lower-cap arm is a launch
qualification and will have its own label in the timing comparison.

The transfer finished with the full publisher SHA-256 and **14.36 GiB**
free on E:. The 2.5 GiB condition qualified and returned `READY` in
**9.67 seconds**. The loaded server reported 256 MiB of CPU attention KV
and 402 Hadamard-folded weights. The same four-source coding payload as
the earlier PTQ1_0 case is now registered with drafting off.
[Stock Q2_0 qualification](../../../reports/2026-12-17-bonsai-stockq2-greeting.md)

The four-source stock Q2_0 request rendered byte-for-byte identically
to the earlier PTQ1_0 request and used **501 tokens** on both. The stock
run used 2.5 GiB resident, four CPU threads, batch 16 and no MTP. The
existing PTQ1_0 case uses a different binary, resident cap, batching and
MTP profile. A comparison of these usable profiles keeps those factors
visible. The 8K cache diagnostic follows the replay if it qualifies with
the same resource floors. Slot reservation, token occupancy and process
working set answer different questions.

The four-source run closed at **944.42 seconds** and passed **6/6** with
the same 965-character raw Python answer as PTQ1_0. Its Job ended empty.
The retained PTQ1_0 profile with drafting completed at **789.98 seconds**.
PQ2_0 and the matched draft-free runtime control remain open.
[Completed four-source comparison](../../../reports/2026-12-17-bonsai-stockq2-four-source.md)

**CPU compatibility before the next transfer.** The installed Ryzen 7
5800X runtime reports AVX2. Prism's exact `prism-b12303-ba8becb` source
contains a PQ2_0 AVX2 path with a fallback that does not require VNNI.
Intel AVX-VNNI timings in the merge discussion are a different hardware
profile. The report there about fourth-code values refers to older
Bonsai 2 files. Verify any packing-level differences on the exact 2.5
artifacts before drawing that conclusion here. Use the already installed
Q2_0 file on both engines before spending disk space on PQ2_0.
[Prism CPU implementation](https://raw.githubusercontent.com/PrismML-Eng/llama.cpp/prism-b12303-ba8becb/ggml/src/ggml-cpu/arch/x86/quants.c) ·
[Original PQ2 kernel comparison](https://github.com/PrismML-Eng/llama.cpp/pull/206)

**8K reuse is verified within one running server.** The cold slot
reserved 512 MiB F16 KV and 149.62 MiB recurrent state. With the same
2.5 GiB cap and prompt, moving from zero to two context checkpoints
restored 153 of 157 prompt tokens and saved 46.08 seconds on the repeat.
The checkpoint comparison still owes edited and long editor prompts.
[Measured allocation and exact repeat](../../../reports/2026-12-17-bonsai-stockq2-context-reuse.md)

**Next exact packing acquisition.** The same stock Q2_0 and 15-token
greeting returned exactly `READY` on both CPU binaries. The tested
b13016 setup took 9.67 seconds. The older Prism CPU variant took 38.02
seconds with the same arguments and resident limit. Both loaded 402
Hadamard-folded weights. One cold sample per build is a compatibility
control, so repeat before treating the difference as a stable rate.

Plain PQ2_0 needs **19.26 GiB** free with the usual 12.5 GiB reserve.
E: had **14.35 GiB** free. The candidate for exact retirement is the
inactive **10.28 GiB Sarvam 30B Indic IQ2_M** file. Its reported coding
draft passed 34/34 in isolation, while the whole reply exceeded its
output cap and the two Hindi controls translated a protected filename.
The pinned remote file returned a matching binary prefix and total size.
Keep the official Sarvam Q4 and unfinished editor and Hindi tests open.
Preserve both installed Bonsai packs for a three-packing comparison.
[Sarvam 30B report and pending cases](../../model-research/2026-12-11/sarvam-30b-iq2-m-indic.md) ·
[Pinned PQ2_0 source](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/28a7093cc25bc151cc2b284c5570f12ce343fdcf/Ternary-Bonsai-2.5-27B-PQ2_0.gguf)

The exact retirement completed and lifted free space to **24.62 GiB**.
The pinned **6.76 GiB** PQ2_0 transfer is active. Its full SHA-256 and
one-slot Prism launch still need their own receipts. Run draft-free
PTQ1_0 and PQ2_0 on the same Prism CPU binary and 2.5 GiB profile as
the recorded Q2_0 greeting. Preserve the matched source test and a cold
and exact-repeat benchmark for the qualified candidate.
[Exact prior Q2 runtime pair](../../../reports/2026-12-17-bonsai-q2-llama-vs-prism-cpu.json) ·
[Sarvam 30B retirement with restore proof](../../../reports/2026-12-17-sarvam30-retirement-for-bonsai-pq2.json)

**14:16 IST.** The full PQ2_0 hash matched. All three no-draft packs
returned the exact greeting on the same Prism CPU binary and 2.5 GiB
profile. PQ2_0 took **16.20 seconds**, PTQ1_0 **19.02**, and stock Q2_0
**38.02**. PQ2_0's four-source coding case is registered against the
existing PTQ1_0 and upstream Q2_0 evidence.
[Matched packing results and exact receipts](../../../reports/2026-12-17-bonsai-prism-three-packing.md)

### PQ2_0 coding and tuning sequence

The draft-free coding replay rendered the same 501-token input as the
two earlier coding passes. Its first visible code arrived at **436.17 s**
with batch and microbatch 16. Save the terminal outcome and evaluate the
unchanged source before selecting the next arm.

1. Measure batch and microbatch together at 64 and then 128 on the same
   Prism CPU build, artifact, four-thread pools and request. Preserve the
   original prompt hash and report whether native output changes. Record
   compute buffer bytes and both prefill and full request time.
2. Hold the best verified batching condition and compare `draft-mtp`
   with one proposal against plain generation. Qualify the existing
   external MTP head with the exact PQ2_0 tokenizer and runtime first.
   Follow with three proposals only after an accepted-target trace and
   verified output. Keep the pinned head and record proposal acceptance.
3. Give any longer coding diagnostic its own deadline and preserve the
   frozen 1,200-second attempt. Compare real changed-policy editor saves
   when the workstation admits the dedicated client and native server.
[Existing external draft evidence](../../../reports/2026-12-15-bonsai-external-mtp-artifact.md)

The batch-16 run exhausted the 1,200-second limit after **952 matching
characters**. Its isolated behavior result stays ungraded. Use a fresh
batch-64 control to see whether faster prefill is sufficient to deliver
the complete answer within the same budget.
[Frozen batch-16 outcome](../../../reports/2026-12-17-bonsai-pq2-four-source.md)

**15:03 IST.** Batch 64 produced the matching full reply at 1,149.83 s
and passed 6/6. First code improved from 436.17 to 396.91 s. Compute
reserve rose from 9.06 to 36.25 MiB and attention KV stayed at 256 MiB.
Return to batch 128 and independently verified MTP comparisons after the
official Sarvam 30B precision and Indic controls. The same changed-rule
editor coverage remains open for Bonsai.
[Completed batch-64 replay](../../../reports/2026-12-17-bonsai-pq2-batch64-four-source.md)
