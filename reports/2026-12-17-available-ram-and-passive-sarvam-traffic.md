# Available memory with the desktop open

The workbench and generation measurements answer two different questions.
Windows can release resident pages and still have little room for new
private allocations. Once a mapped model runs, its current working set
can be far smaller than the amount of data that moves through memory.

| Observation | Available RAM | Available commit |
|---|---:|---:|
| Before trimming idle Gradle workers | 4.26 GiB | 12.04 GiB |
| Immediately after | 4.37 GiB | 12.03 GiB |
| Six seconds later | 4.87 GiB | 12.10 GiB |
| Last qualifying Qwen4 sample, later | 7.86 GiB | 12.39 GiB |
| Continue open and model selected | 6.59 GiB | 10.52 GiB |
| Three seconds after the owned window closed | 7.67 GiB | 12.19 GiB |

Five of six candidates qualified. The worker had to match the same user,
Gradle role, executable, creation time and a live process handle. It had
to be over an hour old, with no child process. Across 15 seconds the
limits were 0.032 CPU seconds, 16 KiB I/O, four new page faults and at
most 1 MiB resident growth. All five were still alive after the check.
No application was closed by the trim. Reactivating these pages can cost
time later. Other desktop activity can change available memory, so the
later peak cannot be attributed solely to trimming.

The Qwen4 1.25 GiB resident profile needs 7.25 GiB RAM and 12 GiB
commit **after** opening the editor. This check verified the model
selection and unchanged fixtures. It sent no inference requests.
For this workspace, schedule a future opening near **8.6 GiB RAM and
14 GiB commit** using the observed editor cost. Recheck the original
native limits regardless of this estimate.
[Workbench evidence](2026-12-17-qwen4-after-path-routing-workbench-capacity.json)

## What the smaller Sarvam profile costs

During the official 30B Q4_K_M coding request, 25 passive samples captured
120.8 seconds of generation. The process stayed near 1.25 GiB resident.
The lowest available system RAM in that interval was 6.68 GiB.

| Interval | Progress in logged tokens | CPU seconds per second | Physical disk reads | Physical disk writes |
|---|---:|---:|---:|---:|
| First ~40 s | 30 | 3.18 | 165.8 MiB/s | 170.9 MiB/s |
| Middle ~40 s | 13 | 1.66 | 138.6 MiB/s | 260.9 MiB/s |
| Last ~40 s | 23 | 2.87 | 649.6 MiB/s | 20.2 MiB/s |

The process reported **35,563,676 page faults** and zero additional
explicit read bytes over the interval. Mapped reads can occur outside
that per-process read counter. The physical disk hosting the model
averaged **318.2 MiB/s reads** and **150.6 MiB/s writes** for the whole
machine. Other activity shares these counters. The data cannot quantify
which portion belonged to the model, or how many faults required storage.
The 66-token difference uses periodically logged counts. It is a partial
interval. Sarvam did not finish within the 1,200-second whole-request
limit. At cancellation the server logged 772 generated tokens and an
average decode speed of 0.66 tokens per second. These are progress
counters. The request has no terminal completion or final answer score.

[Measurement receipts](2026-12-17-available-ram-and-passive-sarvam-traffic.json) ·
[Earlier idle renderer release](2026-12-17-qwen35-0p8b-hindi-path-copy.md) ·
[Direct-I/O and tracing controls](2026-12-17-upstream-tandem-cache-switches.md)
