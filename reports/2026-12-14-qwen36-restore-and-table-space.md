# E: storage recovery and Qwen3.6 restore preflight

NTFS compression recovered **367.71 MiB** across **1,077 published
experiment-table pages**. Each page retained its original file identity,
SHA-256 and committed Git blob. A disposable page reproduced its
original bytes and identity after both compression and decompression.
The drive moved from **12.67 GiB** to **13.03 GiB** available. Model and
runtime file changes totaled zero. [Exact allocation and proof](2026-12-14-qwen36-restore-and-table-space.json)

The pinned Qwen3.6 Q4 artifact responded to a 4,096-byte range request.
Its total remote size was **22,134,528,992 bytes** and the publisher
SHA-256 matched the recorded restore pin. The pinned Bolt-74B request
also returned the exact previously verified prefix, which matches the
resident Bolt file. Both checks fetched header bytes only. [Qwen3.6
publisher artifact](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/blob/a483e9e6cbd595906af30beda3187c2663a1118c/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf)
· [Earlier Bolt restore receipt](2026-12-14-qwen4-rotation-restore-verification.json)

| Restore check | Result |
|---|---:|
| Exact Qwen3.6 artifact | 20.61 GiB |
| Required space with the 12.5 GiB reserve | 33.11 GiB |
| Latest measured free space | 13.03 GiB |
| Additional space required | 20.08 GiB |
| Projected margin after a later exact Bolt-74B rotation | 0.42 GiB before transfer scratch |

The Bolt projection counts its one locally allocated file record.
Its text artifact is still needed for outstanding coding and file
cases, and its vision projector remains a separate qualification.
The projected margin assumes a single on-volume copy of the restored
model. Recheck the volume immediately before any rotation or download.
[Bolt-74B checklist](../docs/model-research/2026-12-11/nemotron-bolt-74b.md)

The archived Qwen3.6 run used stock llama.cpp b11562. The installed
`llama-server.exe` and `llama.dll` match the archived stock hashes.
The replay still requires dependency verification and a fresh
native qualification. [Archived stock hashes](2026-10-16-runtime-controls.json)

The LFM3 inventory and worker-pool trial continues sampling against its
5.25 GiB RAM floor. The two compact Qwen3 schema arms retain the same
native model, runtime, seed, prompts and CPU settings as the earlier
Lantern comparison. Their schema constrains a citation string and five
integers. The expected paths and delays remain outside the schema. The
compact trials use the existing lower-RAM window and yield to LFM3's
reservation. Both typed arms closed after 160 admission samples each.
Q4 stayed outside the required window. Q8 had 151 outside-window
samples and nine samples where admission could not be verified.
Neither launched or sent a prompt in that window. A subsequent window
admitted both quants. Each returned valid JSON and missed the policy
answers in both cases. [Completed schema comparison](2026-12-14-compact-qwen3-lantern-schema.md)
