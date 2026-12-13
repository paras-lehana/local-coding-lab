# Qwen3.5-0.8B vision projector and screenshot comparison

Acquired the **204,987,232-byte F16 projector** from the same Unsloth
revision as the installed Q6_K and Q8_0 text weights. A bounded 64 KiB
header read identified the Qwen3VL merger and 154 tensors. The header's
12 encoder blocks, 768-wide embeddings, 16-pixel patches and 1,024-wide
projection match Qwen's published configuration. The CPU runtime's actual
help output lists explicit projector loading and CPU placement. A native
image request has yet to qualify this combination.
[Pinned F16 projector](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF/blob/6ab461498e2023f6e3c1baea90a8f0fe38ab64d0/mmproj-F16.gguf)
· [Qwen configuration](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/config.json)

## Exact storage recovery

| Measurement | Bytes |
|---|---:|
| E: free before recovery | 13,534,208,000 |
| Recovered on E: before transfer | 133,312,512 |
| E: free after verified transfer | 13,462,532,096 |
| Reserve including the queued tests' 32 MiB headroom | 13,455,327,232 |
| Margin above that reserve after transfer | 7,204,864 |

Removed the old 64 MiB timed-range sample and four pip HTTP-cache wheel
bodies. Each wheel matched the publisher's digest and byte count. The
affected cache entries were Playwright 1.65.3, NumPy 2.5.3, Pillow 12.3.0,
and hf-xet 1.7.0. The first download stopped at 8 MiB when its remaining-space
check failed while the partial file was open. After checking the same
reserve, the retry resumed with HTTP 206 from the exact byte offset.
It verified the complete file before publishing the local path.

- Artifact SHA-256 `56e4c6cfe73b0c82e3e82bc518d7591997e61d81f723fc41a586f4fa69ea2453`
- Acquisition receipt SHA-256 `614f7ac8532b3b06dc154164c2f6c4a8347e1c5b62ed70239f40e008a0f9c547`
- Resume receipt SHA-256 `49da12099aca10f71cce3d6d5ace8274b4923ca4f6bad40ec4a9f58e509f9db8`

## Registered native work

After the [compact file-discovery observer](2026-12-13-qwen35-0p8b-matched-file-discovery-queue.md)
closes, run two owned Jobs. Q6_K and Q8_0 each get the exact diagnostics
screenshot and a matched omission control. The projector remains loaded in
both inputs. Keep the same prompt, seed 73, temperature zero, 1,024 output
tokens and 600 seconds per request. The server uses one 16K CPU q8 KV
slot, thinking off, and CPU vision placement. The 2 GiB working-set ceiling
stays fixed for both precision arms. Fresh admission requires 6.5 GiB
available RAM and 12 GiB available commit. Keep the 3 GiB running floor and
the existing reviewed Windows stop evidence.

The decision requires native image encoder and decoded image-token evidence
for the supplied-image reply. The omission must carry zero image tokens.
Check exact JSON, ordered diagnostics, path, line and column numbers and
the absent build commit. Transport, OCR quality and inference timings stay
separate. The same screenshot underlies prior Qwen4 and Gemma experiments.
Their runtime and model settings limit latency comparisons.
[Qwen4 screenshot evidence](2026-12-06-qwen4-35b-q4-vision-diagnostics.json)
· [Gemma screenshot evidence](2026-12-07-gemma3-12b-qat-cpu-vision-pair.json)

Both quant launch settings were validated offline. The observer acknowledged
plan SHA-256 `331074580c9e124f0e3db4885a30f0e4cc76c29cacd742867d13050dac6efd0e`.
There were zero new native vision requests and zero new vision grades at
registration. [Per-model record](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md)

## Review the batched native media log at closeout

The prepared collector requires the older `encoding image slice` message.
The pinned llama-server source also batches the encoder and emits
`encoding mtmd batch`. The Qwen4 and Gemma archives used that route.
Their request logs contain **882 and 256** successfully decoded image tokens,
respectively. Both omission logs show zero. A null vision grade from the
legacy marker does not establish an image-processing failure.
[Pinned batching code](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-context.cpp#L901-L937)
· [Pinned decoder and completion record](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/mtmd/mtmd-helper.cpp#L161-L186)
· [Archived request and reply evidence](2026-12-13-archived-native-screenshot-delivery.json)

After the existing observers finish, verify the request and response hashes,
terminal stream and owned Job receipt. Run these from the repository root
with the stored path for each case. If a packet and its decode evidence
agree, apply the original rubric to the unchanged reply.

```powershell
python scripts/review_media_log.py path/to/image-present/native-request-log.bin image
python scripts/review_media_log.py path/to/image-omitted/native-request-log.bin omitted
```

The registered postflight observer now performs this review automatically
after the native scope closes. The grader checks the six evidence file
hashes, frozen request, completed native media batches, matching streamed
answer and original deadline. The archived Qwen4 and Gemma results
reproduced. Both compact request layouts also passed an authored replay
using Qwen4 archive bytes. The compact models still need native image
requests. [Grader and observer verification](2026-12-13-screenshot-grader-and-compact-postflight.json)

The subsequent Q8 review-path repair re-registered the vision worker and
its grader. The earlier receipt documents the original waiting processes.
Use the new queue receipt for the current plan hashes.
[Queue recovery](2026-12-13-qwen35-0p8b-q4-rotation-and-queue-recovery.json)
