# HotRod Windows input at 64K and 128K

HotRod's Windows text reader and context guard accepted all eight frozen
Qwen4 source packets. The 128K cold request carried **98,332 input IDs**
on a **536,068-byte** pipe line. Every accepted ID matched the stock
Qwen4 tokenizer witness in order. [Exact results](2026-12-14-hotrod-occupied-stdin-witness.json)
· [Stock token packets](2026-12-14-qwen4-occupied-64k-128k-packet-recheck.md)

| Slot | Cold, repeat and middle edit, each | Omitted history | Native boundary check |
|---|---:|---:|---|
| 65,536 | 49,123 IDs and 267,657 bytes | 67 IDs | A one-token input accepted 65,527 reserved output positions and rejected 65,528 |
| 131,072 | 98,332 IDs and 536,068 bytes | 67 IDs | A one-token input accepted 131,063 reserved output positions and rejected 131,064 |

Each real packet reserved 1,024 output positions. Both Windows pipe streams
used CRLF between requests and ended with an unterminated omitted-history
request. The text parser preserved `ckpt=0` on that final request. The
fixtures also cover invalid integers, IDs outside the pinned 248,320-token
vocabulary, an overflowing additive context expression and `STOP` framing.
The positive context-boundary control used `pin=1` and the parser returned
that value. Checkpoint and pin behavior during a real forward pass remain
open. The parser's guard reserves eight extra positions. The benchmark keeps
its own 128-token planning margin.

The Python server source uses the same eight-position allowance. Its
single-request path builds the comma-separated ID line, then writes and
flushes it while holding a write lock. Those are source observations.
The executed pipe test used the standalone C++ witness and its own sender.
[Server source](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/serve/server.py)

The witness compiled the Windows `_read` thread, `GEN` parser and
context/vocabulary guards extracted from pinned HotRod `e7de63f`. It
used MSVC 14.50 in a bounded Job, followed by a bounded pipe replay per
slot. All three Jobs exited successfully and were empty at cleanup. The
standalone executable imported no CUDA libraries. It loaded zero model
weights and ran zero forward passes. Text transport, HTTP serialization,
lookup I/O, KV residency and final code correctness have separate evidence.

To build the witness, run the generator with the pinned
`src/program/generate.cpp` and an unused `witness.cpp` output path. Compile
with `cl /std:c++20 /EHsc /O2 witness.cpp`. Run the executable with context
size and vocabulary size, then send ASCII text lines in the form
`GEN 1024 1,2,3` through stdin. An accepted line records its input size,
output allowance, checkpoint and pin flags, and the complete parsed vector.
Generate the actual IDs using the pinned packet recipe. The initial
preflight ended before compilation when the GGUF inspector omitted the
vocabulary array by design. The completed replay pins the prior native
vocabulary result on the same metadata shard. [Generator](../scripts/prepare_hotrod_stdin_witness.py)
· [Vocabulary evidence](2026-12-14-qwen4-ple-metadata-route-windows.md)

Use the same input vectors in the weighted test after the literal and
lookup-mode controls. Record first visible text, input and cached-token
counts, edit-triggered prefix reuse, resident and committed RAM, VRAM and
final grades. A repeat should retain the prior rule. A middle edit should
enforce the new rule. The omitted-history case should decline to cite a
source it did not receive. The weighted queue kept its existing admission
and the test used no GPU time.
