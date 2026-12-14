# Flash-Next loop controls with the archived long chat

The signed Strata 0.1.79 Windows frontend passed all **nine** upstream
loop-control tests. It forwarded explicit depth settings over Chat
Completions, Responses and Messages. With a two-pass adapter reported by
the mock engine, the frontend accepted one and two passes and returned
HTTP 400 for an unsupported third pass. No model weights were loaded.
[Publisher tests](https://github.com/Niko1221/Strata/blob/68d642db54d4e41054f74ff09d9d173dbcaa446d/terminal/serve/test_loop_controls.py)
· [Exact local receipt](2026-12-15-flash-loop-frontend-replay.json)

I replayed the exact archived request whose original native prompt had
**51,534 tokens** and ended without visible text. The accepted replays
kept the same messages, **2,048-token** reasoning budget, **8,192-token**
output cap and seed 73. The three requests rendered identical input at
the mock engine boundary. The frontend's byte tokenizer produced **244,721
byte tokens** per call. This count measures the replay framing. The native
token count comes from the original archive.
[Original native delivery](2026-12-13-flash-long-history-close-retry-controls.json)

| Request | HTTP | Engine boundary |
|---|---:|---|
| `loop_passes=1` | 200 | Same rendered prompt and explicit one-pass key |
| `loop_passes=2` | 200 | Same rendered prompt and explicit two-pass key |
| Repeat `loop_passes=1` | 200 | Same request bytes and same rendered prompt |
| `loop_passes=3` | 400 | No engine call |

All three accepted streams reached their terminal event. The upstream
tests also verified that automatic one-pass routing is opt-in and that
an explicit two-pass value wins when thinking is disabled. Leave the
automatic routing off for the first held-out comparison. Keep depth
explicit, then verify the native cache and final answers on the same
prefix. The replay provides no native quality, memory or throughput
score. [Stock, bypass and two-pass experiment order](2026-12-15-flash-loop-windows-release.md#matched-coding-and-context-comparison)

The loopback tests ran in a one-process **128 MiB** Windows Job, with
the telemetry sampler disabled. The Job closed in **12.14 s**. The
lowest observed available physical RAM was **3.66 GiB**. HotRod's direct
lookup observer retained the weighted reservation.

The next standalone CLI attempt briefly lowered free space to **12.30 GiB**
before the first payload write. Pre-sizing the **248,361,984-byte** Windows
executable temporarily reserved about **462 MiB** on this NTFS volume.
The attempt removed its exact partial files and recovered the allocation.
The staging check now accounts for the measured temporary reservation
before sizing the file. The signed frontend used the separate model-free
test bundle.

Compression recovered **98.5 MiB** from three pinned inactive CUDA
toolkit files. The Dhir runtime and the toolkit had byte-identical copies
of the same cuBLAS DLL. Sharing their storage recovered another **476.0
MiB**. Both original paths still resolve to the same pinned bytes, and E:
rose to **13.31 GiB** free before the CLI retry. [Allocation and SHA-256 receipts](2026-12-15-flash-loop-frontend-replay.json)

The subsequent stage installed only the pinned `strata.exe` and the
libraries and license files it needs. It reused both exact CUDA DLLs
from the existing engine through same-volume links. The observed free
space stayed above **12.85 GiB** during writes. The first hardware-disabled
CLI launch closed with Windows status `0xC000012D` under the **160 MiB**
Job ceiling. The **384 MiB** attempt reached **227 MiB** of measured
process commit before Windows returned the same status. The six local
images total about **825 MiB** of virtual image space. The **1 GiB**
Windows Job reached the parser with CUDA devices hidden. The standalone
binary accepts flags directly after `strata.exe`.

| Native CLI control | Result |
|---|---|
| Plain `--help` | Exit 0 in 0.27 s |
| `--loop-adapter` with `--loop-passes 2 --loop-cd-omega 0 --help` | Byte-identical help, exit 0 in 0.17 s |
| Unknown CLI flag | Printed the expected rejection, then Windows logged an access violation during exit |

The successful help controls peaked at about **457 MiB** of process commit.
They verify that the installed Windows binary accepts the loop flags before
loading. The full adapter, cache and coding runs still require the base
weights and fresh weighted admission. All three Jobs closed.
