# Event reconciliation grading on the Windows WASI runner

The isolated Windows grader is ready for the first complete event answer.
It runs the existing twelve behavior groups against the exact reviewed
candidate bytes and records standalone errors without assigning a score.
Each guest confirmed denied directory listing, file creation, and socket
creation. The runner gave it no host mounts, inherited environment, network,
or threads. [Frozen event contract](../benchmarks/checks/event-reconciliation-v1/README.md)

| Authored control | Behavior | Additional evidence |
|---|---:|---|
| Reference using sorted version groups | 12/12 | Clean console |
| Last arrival overrides earlier versions | 7/12 | Fails permutation and seeded cases |
| Missing implementation function | Unscored | `AttributeError` during load |
| Missing colon in function definition | Unscored | `SyntaxError` during load |
| Correct implementation that prints | 12/12 | Console-write violation recorded separately |

The controls ran in pinned Wasmtime 50.0.4 and CPython 3.12.0, with a
128 MiB guest memory cap, 3.9 billion fuel units and an eight-second guest
timeout. Every control closed its owned Windows Job. The controls took
3.55 to 4.27 seconds each, with up to 346 MiB of host Job commit. The host preparer
pins the checker and reviewed candidate by SHA-256. A test also passed
by refusing to load the source when a packet was sent to ordinary host
Python. [Control receipts](2026-12-15-event-wasi-packet-controls.json)
· [Packet preparer](../scripts/prepare_event_reconciliation_wasi.py)

At this checkpoint, both the compact Q4 event observer and HotRod remain
live in prelaunch. Ollama reported zero loaded models, and the lab had no
finished inference process to unload. The five controls use authored code.
The first weighted event result and its quality score remain pending.
[Live event lane](2026-12-15-qwen3-q4-event-ready.md)
