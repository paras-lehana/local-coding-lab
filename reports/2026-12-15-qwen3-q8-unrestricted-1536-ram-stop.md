# Qwen3 0.6B Q8 unrestricted reasoning at the 1,536-token allowance

The unrestricted reasoning request passed the old 1,024-token cap and reached
**1,166 generated tokens** in the server's last progress line. The saved
stream has **1,164 reasoning fragments and zero visible answer characters**.
Windows available physical RAM reached **2.357 GiB**, triggering the
unchanged **2.50 GiB** stop floor. The case remains ungraded.
[Native request, stream, memory and cleanup receipts](2026-12-15-qwen3-q8-unrestricted-1536-ram-stop.json)

| Unrestricted run | Input | Output observed | Visible answer | End state |
|---|---:|---:|---:|---|
| 1,024 output allowance, 90 s deadline | 337 | 1,024 terminal usage | 0 characters | Output cap |
| 1,536 output allowance, 150 s deadline | 337 | 1,166 last server progress | 0 characters | Physical RAM stop |

The request payload changed only the output allowance, and the collector's
deadline increased separately. The runtime, sampler, working-set cap,
CPU Q8 KV formats, and rendered input were the same. The earlier
**1,022 reasoning fragments** match the beginning of the longer stream
byte for byte. The longer stream has no final usage record, so the last
server progress count is an observation rather than a terminal token
total. [Matched 1,024-token runs](2026-12-15-qwen3-q8-resident1-native-pair.md)

The first extension attempt was stopped before load at **4.395 GiB**
available physical RAM. The next attempt reused the unused exact review,
verified model and command pins and rechecked the system history.
It entered at **4.701 GiB** available RAM while the model later peaked
at **0.780 GiB resident**. The owned process exited, its Job emptied and
the checked Windows event records stayed identical. The 384-token
reasoning arm's separate physical RAM stop remains on record.
[First admission and Qwen4 planner scope](2026-12-15-remaining-batch-and-reasoning-admission.json)

The unrestricted arm still needs a window that sustains the existing
RAM floor through a terminal reply. This run establishes extra reasoning
past the smaller cap. It leaves the quality of any final code open.
