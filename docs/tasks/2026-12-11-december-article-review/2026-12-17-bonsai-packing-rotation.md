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
