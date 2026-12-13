# Qwen4 replay worker and compact capacity closure

The [Qwen4 replay worker](../scripts/replay_qwen4_file_final.py) now accepts
one specific arm at a time. The owned wrapper starts a fresh process using
the archived one-slot 4K command. A warm arm makes its separate one-token
primer request before the measured request. The worker validates the rendered
prompt and exact token IDs against the native calibration before either
request can generate.

| Check | Outcome |
|---|---|
| All eight exact request packets, including the catalog and cue controls | Passed using archived native vectors and intercepted response transport |
| Wrong server slot count, altered rendered input, wrong token of the same length | Rejected before any generation request |
| Unexpected cached tokens on cold or missing reuse on warm | Rejected for grading |
| Changed request file or stream without a terminal marker | Rejected |
| Complete streamed archived answer through the existing rubric | 9/9 facts and 8/8 citations in all eight offline cases |

Native Qwen4 admission closed before launch. The preserved profile asks for
8 GiB available system RAM and 7,000 MiB free VRAM. Windows reported
2.48 GiB and 6,375 MiB on the final admission-only check. The fixture and
rubric are public synthetic data. The offline controls do not add any new
model grades or cache measurements.
[Packet and token calibration](2026-12-13-qwen4-six-file-native-token-calibration.md)

The compact coding monitor exited after 900 samples over two hours.
Its peak was **2.89 GiB available** against the **6 GiB** admission floor.
It collected no native attempts. The 4,096-token follower closed with
its 2,048-token baseline pending. The Qwen3.5-0.8B Q6 and Q8 coding and
the larger-cap controls remain queued work. Existing Q4, LFM3,
occupied-context and priority observers continue independently.
[Capacity and verification receipts](2026-12-13-qwen4-file-replay-worker-and-compact-closure.json)
