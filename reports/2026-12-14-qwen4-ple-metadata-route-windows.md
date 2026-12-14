# Qwen4 lookup-table routing on Windows

The existing experimental loader rejected the planned `ple-only:` argument when the external file used the same name as a numbered split. Its basename matching treated the marked path as an ordinary split and attempted to open the literal prefix as part of the Windows filename. Adding `::$DATA` to the exact same NTFS file made its name distinct during split selection. The loader then recognized the `ple-only:` argument and logged an override of `per_layer_token_embd.weight`.

| CPU metadata control | Result | Peak working set |
|---|---|---:|
| Stock runtime and ordinary numbered shards | Vocabulary loaded | 119.52 MiB |
| Experimental runtime and ordinary numbered shards | Same 248,320-entry vocabulary and 11 witness token IDs | 119.15 MiB |
| Experimental runtime and marked source with the same basename | Rejected while opening the literal marked path | 26.58 MiB |
| Experimental runtime and marked source with the explicit NTFS stream suffix | Exact table override and matching vocabulary witness | 119.22 MiB |
| Experimental runtime and marked source without the lookup tensor | Expected missing-table rejection | 53.73 MiB |

The witness opened the actual shard directories through the compiled loader in vocabulary-only mode. It recorded matching mapped bytes near both ends of the existing tensor and matching Windows file identities for the two path spellings. The full tensor-plus-header digest had already matched the publisher's **11,520,258,240-byte** standalone table. The next inference trial can use this path to avoid creating that extra **10.73 GiB** copy. It will verify actual short replies and token usage under a fixed profile before any higher-precision model is selected. [Recorded full lookup digest](2026-12-12-lfm3-q6-sql-deadline-and-qwen4-lookup-match.json)

The corrected native comparison is queued after the current LFM3 source-format and output-budget trials. It retains the original **7–10 GiB RAM** load thresholds and the **12 GiB** commit threshold. It requires matching `READY` outputs and token usage for the ordinary and alias-backed paths, the real override log, a missing-table rejection before endpoint startup, and clean closure of each owned Job. The native comparison remains before load. [Verified successor](2026-12-14-qwen4-ple-alias-native-successor.json)

A one-time working-set trim targeted only the newly created waiting process. Its sampled resident memory fell from **55.2 MiB** to **6.0 MiB** at the later check. Private commit stayed at **44.7 MiB**. Host available RAM was **2.69 MiB** higher at the second short follow-up sample. The observer and its predecessor stayed live.

## Higher-precision metadata checks

All three published Unsloth trunk directories reached the compiled vocabulary-only loader using the existing table. The loader registered **912 tensors** per arm, comprising **911** from each trunk directory and the external lookup. Each arm matched the ordinary reference's vocabulary and all 11 witness token IDs. The Q4 control without the table stopped at the missing numbered split. Each range matched the pinned publisher-prefix digest. [Publisher's pinned GGUF revision](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad)

| Published trunk | Logical trunk file size | Physical temporary metadata allocation | Loader outcome |
|---|---:|---:|---|
| UD-Q4_K_M | 23.66 GB | 10.50 MiB | Directory and explicit table accepted |
| UD-Q5_K_M | 27.02 GB | 10.50 MiB | Directory and explicit table accepted |
| UD-Q6_K | 29.19 GB | 10.50 MiB | Directory and explicit table accepted |

These trials used bounded publisher ranges and temporary sparse files with the correct directory and logical file length. The first attempt used Python's file extension and consumed disk space before the system refused it. Removing the fixture returned E: from **1.57 GiB** sampled free to **13.05 GiB**. The retry first verified the native EOF procedure with a 129 MiB disposable file, then checked allocation and the disk reserve after each bounded extension. It removed all three sparse fixtures after recording their receipts. Generation, weighted-loader compatibility and coding scores require the separate full-weight trial. [Microsoft sparse-file operations](https://learn.microsoft.com/en-us/windows/win32/fileio/sparse-file-operations) · [Three publisher-directory receipts](2026-12-14-qwen4-unsloth-fixed-table-metadata-qualification.json)

At the fresh **13.04 GiB** free-space sample, a qualified table-reuse path would fit UD-Q6_K with **0.57 GiB** above the 12.5 GiB reserve after hypothetical retirement of the exact Bolt 74B and Sarvam-M files. The copy-based route would also need Sarvam 30B under the checked combinations and would leave **0.12 GiB** above reserve. Recheck exact model hashes, restore availability, pending cases and live dependencies before any retirement. The three potential donor weights are still installed. [Read-only disk calculations](2026-12-14-qwen4-ple-reuse-current-disk-margin.json)

[Five native metadata receipts and mapped-byte controls](2026-12-14-qwen4-ple-metadata-route-windows.json)
