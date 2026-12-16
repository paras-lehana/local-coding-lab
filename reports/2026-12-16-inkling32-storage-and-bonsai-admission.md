# Compact Inkling transfer and Bonsai coding admission

**Transfer completed and verified.** The resumed download reached the pinned
byte length. A separate guarded file check matched the full SHA-256 and
renamed the complete partial file. E: then had **17.11 GiB** free. The
next CPU run requires at least **5.125 GiB** available RAM and **10 GiB**
available commit at dispatch. [Completed transfer and native registration](2026-12-16-inkling32-transfer-completed.json)

**First native admission closed.** The 180-sample window peaked at
9.923 GiB available commit and 5.824 GiB available RAM. The commit
requirement was never reached in that window. A later retry passed the
post-verification memory checks and returned both exact literals.
[First admission receipt](2026-12-16-inkling32-first-native-admission.json) · [Completed native literals](2026-12-16-inkling32-cpu2k-native-literals.md)

**Inkling 2 Mini 32K is the next weight-pack comparison.** Rotating the
archived GPT-OSS 20B MXFP4 weights raised measured E: free space from
**12.66 GiB to 23.93 GiB**. The measured transfer is for the 7,324,162,368-byte
mixed-precision GGUF. The first 16 MiB matched the previously inspected
header before the full-file check. The new pack has exact literal grades.
Coding and source-grounded edits remain open.
[Pinned Inkling package](https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF/tree/1101a9e52698296910262e191abde703e4f9e2ea)

| Check | Outcome |
|---|---|
| Bonsai PTQ1_0, one MTP proposal, frozen TTL/LRU | Zero requests in the renewed admission window. Of 174 samples, one reached the 9.5 GiB commit floor. Peak commit was 9.513 GiB and peak available RAM was 5.633 GiB. Three consecutive eligible samples are required. |
| GPT-OSS retirement | Full installed SHA-256 matched the publisher's pinned 12,109,566,624-byte file. It had one NTFS link, and six inspected launcher and editor settings had no reference to it. The pinned restore endpoint served an exact 4 KiB range. |
| Inkling disk budget | 19.82 GiB initial free space requirement includes 12.5 GiB general reserve and 512 MiB additional staging headroom. The Windows pagefile is on C:. |
| Memory ownership | The sampled inference inventory was empty and Ollama reported zero loaded models. The waiters remained in place. Windows already counts standby pages as available RAM. |

The first storage attempt stopped before scanning the engine inventory
because its log directory was absent. The weighted observer acknowledged
release, and no model file was removed by that attempt. The new scope
created the required directories before the inventory checks and retired
the single verified file. It can yield the transfer if a higher-ranked run
qualifies and resume from the pinned partial download.

## Follow-up tests

1. Check the entire Inkling file against the publisher checksum. First use
   the previous Inkling test's one 2K CPU slot, F16 K/V, 1.5 GiB resident cap,
   no speculative decoding and native `minimal` effort. Keep its original
   English and Hindi requests and measure verified visible replies. The
   32K filename identifies the pack, while the configured slot is 2K.
2. On successful literal delivery, compare `none` with `minimal` plus a
   128-token reasoning ceiling on the frozen SQL prompt. Verify both the
   rendered setting and the first visible SQL, then grade exact executable
   behavior. Extend to six-file delivery, changed-source recall and a saved
   edit before assigning it an editor rank. Test Q8 K/V with a matched
   attention backend separately.
3. Keep GPT-OSS's bare SQL result at **20/20 frozen and 5/5 held-out**. Its
   complete six-source final, retention and saved edit still need a restore.
   The Qwen4 and LFM3 weighted reservations continue under the same
   resource thresholds.

[GPT-OSS restore pin](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/tree/41e8a94d15d62070b36cf4553a0250717ecf46b8)
· [GPT-OSS results](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md)
· [Inkling placement and cache estimates](2026-12-14-inkling-mini-8gb-ladder-windows-preflight.md)
· [Exact storage and admission receipts](2026-12-16-inkling32-storage-and-bonsai-admission.json)
