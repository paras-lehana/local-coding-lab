# Qwen3 0.6B Q8 · smaller working-set trial

I queued a separate **1 GiB working-set profile** for the Qwen3 reasoning
comparison. The earlier thinking-off run peaked at **0.780 GiB resident**
and **0.227 GiB private memory**. That makes 1 GiB a plausible cap for a
fresh test with the same 2K slot. The new cap still needs its own
residency and speed measurements. [Earlier native run](2026-12-15-qwen3-q8-event-result.md)

**Later the same day.** The original thinking-on run reached generation
at a similar 0.779 GiB peak working set. It stopped when Windows free
RAM fell below 2.50 GiB. The 1 GiB profile later ran both requests.
Both hit the output limit. [Exact RAM-stop evidence](2026-12-15-qwen3-q8-reasoning-384-ram-stop.md)
· [Native 1 GiB results](2026-12-15-qwen3-q8-resident1-native-pair.md)

| Setting | Original reservation | Separate 1 GiB trial |
|---|---:|---:|
| Working-set cap | 1.75 GiB | 1.00 GiB |
| RAM reserve and live stop floor | 2.50 GiB | 2.50 GiB |
| Available RAM at native launch | 4.25 GiB | 3.50 GiB |
| Available RAM before review | 4.45 GiB | 3.70 GiB |
| Available commit at native launch | 2.25 GiB | 2.25 GiB |
| Available commit live stop floor | 1.00 GiB | 1.00 GiB |
| Separate stretches with three qualifying 10-second samples | 0 | 6 |

The replay used the same 360 samples and the same 12.5 GiB disk reserve
for both columns. The lower-cap profile had 49 qualifying samples and
15 overlapping three-sample windows in six separate stretches. Peak
available RAM was 4.17 GiB. This checks whether the memory signals
would have qualified. Review overhead, serial ownership, and any later
memory drop can still prevent a launch or cut a run short.
[Exact replay and queue pins](2026-12-15-qwen3-q8-resident1-admission.json)

Use the same pinned CPU-only b11838 runtime, weight file, mmap, 2,048
context, q8_0 CPU K/V and four threads. Enable thinking and collect the
384-token and unrestricted reasoning cases from the original event
prompt. Keep the 1,024-token reply cap, 90-second case timeout and
180-second Job limit. The profile was initially registered behind the
original Qwen3 and Bonsai reservations. The later native report records
the clean dry-run handoff and both replies.
[Original reasoning test](2026-12-15-qwen3-q8-event-reasoning-controls.md)

Ollama reported zero loaded models, and Windows reported no running WSL
distributions during the reclaim check. The trial keeps the desktop apps
open.
