# HotRod Qwen4 long-context HTTP replay on Windows

The real HotRod HTTP handler, Qwen4 chat template and tokenizer delivered
the exact stock llama.cpp token sequence for all eight frozen requests.
Cold, repeat and middle-edit requests survived the HTTP path at both slot
sizes. The omitted-history request stayed at 67 tokens in both slots.
[Exact HTTP receipt](2026-12-14-hotrod-occupied-http-frontend.json)
· [Stock request and vector pins](2026-12-14-qwen4-occupied-64k-128k-packet-recheck.md)

| Configured slot | Cold, repeat and middle edit | Omitted history | Oversize output request |
|---|---:|---:|---|
| 65,536 | 49,123 input tokens each | 67 input tokens | HTTP 400 before engine dispatch |
| 131,072 | 98,332 input tokens each | 67 input tokens | HTTP 400 before engine dispatch |

The probe posted the original JSON bytes to `/v1/chat/completions` on a
new loopback listener, with the archived model alias for each slot. Both
slots passed 1,024 requested output tokens to the scripted engine. The
probe compared full ID vectors at the engine boundary. Both oversize
controls changed only the requested output allowance and raised it to the
declared slot size. No model weights loaded and no GPU time or model
quality score is associated with the scripted replies.

The final replay delivered separate, exact scripted reasoning and
final-text markers and the SSE end event on all eight original requests.
Each bounded Windows Job closed empty. Peak Job commit was 152.04 MiB at
64K and 161.86 MiB at 128K. A prior run checked the combined stream
marker. The first separate-channel attempt deferred at the 4 GiB entry
floor. The later attempt entered under the same resource checks.

The 1,024-token packets activated the pinned frontend's default answer
reservation. Its log reported a **512-token thinking budget**. Keep the
effective thinking cap in the weighted run record, alongside the requested
cap and final-token usage. In particular, match effective budgets before
attributing a quality or latency difference to the runtime.

The frozen requests include llama.cpp's `cache_prompt: false`. In all
eight baseline requests, HotRod's command serializer left `ckpt=0` absent.
Both matched controls added `strata_checkpoint: false` and produced
`ckpt=0` with unchanged input tokens. That flag skips saving the current
turn while allowing reuse of an earlier matching checkpoint. For the
weighted cold comparison, verify a fresh process and log actual cached
tokens. Track actual reused tokens on the warm arms too.
[Pinned HotRod server](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/serve/server.py#L1351-L1354)

The earlier Windows pipe witness independently checked these same token
vectors through the extracted native `GEN` parser. The remaining integration
point is the loaded model receiving the actual HTTP request and producing
a visible answer. Test cold, unchanged-repeat, middle-edit and omitted-rule
cases with one slot and record the real cached tokens, prefill time, resident
and committed RAM, VRAM, response time and final grade.
[Native input witness](2026-12-14-hotrod-occupied-stdin-witness.md)
· [HTTP replay script](../scripts/verify_hotrod_http_prompt.py)

Pass the pinned HotRod source tree, tokenizer directory, frozen packet
directory, stock report, Jinja2 dependency directory, fresh output path,
and slot to the replay script. Add `--verify-channels` to drive both SSE
fields. The replay binds only to an ephemeral loopback port.
