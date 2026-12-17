# Bolt E4B passes all three spoken-configuration controls

Bolt E4B Q4_K_M ran on CPU with a 4K context, the pinned media
projector and a 2 GiB resident ceiling. Both recordings yielded the
exact requested label and retry count as strict JSON. With no recording
present, the response returned the two required nulls.

| Frozen input | Verified answer | Decoded audio tokens | Whole request |
|---|---|---:|---:|
| Audio omitted | `label: null`, `retries: null` | 0 | 14.52 s |
| Original recording | `label: marigold`, `retries: 14` | 154 | 26.86 s |
| Replacement recording | `label: jasper`, `retries: 37` | 156 | 25.17 s |

The test covers structured extraction from these two recordings and
handling the missing recording. Transcription error rate, noisier
inputs, additional languages and editor integration still need their
own tests. The attached-image result retains its separate RAM stop.
[Native audio receipts](2026-12-17-bolt-e4b-4k-audio-native.json) ·
[Image diagnostics](2026-12-16-bolt-e4b-4k-screenshot.md)

## Resource and delivery verification

The lab released the idle Qwen4 observer after 13 readings peaked at
11.689 GiB available Windows commit against its 12 GiB floor. The
observer exited before opening a workbench or dispatching a request.
Bolt qualified at the unchanged 7 GiB RAM and 8 GiB commit floors. Its
worker started in 7.89 s and reached a 2.000 GiB working set. Available
physical RAM stayed above 4.88 GiB and available commit stayed above
9.93 GiB. The Job closed cleanly with unchanged monitored event history.

The first export expected a token-usage event. The frozen audio
requests left `include_usage` unset, and the server attached native
timings to the stop event. The corrected audit verifies the complete
stream, stop reason, timings and original response bytes. It also
verified completed native audio batches for both recordings and zero
audio batches for the omission. The requests and replies remained
identical throughout the audit. Existing screenshot checks still
require token usage. The 11 focused media and stream tests passed.
The matrix records two speech-recognition scores of 2/2 and a separate
exact omission result. [Matrix adoption](2026-12-17-bolt-e4b-4k-audio-adoption.json)
