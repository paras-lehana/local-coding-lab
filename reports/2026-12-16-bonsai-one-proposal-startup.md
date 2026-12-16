# Bonsai 2.5 one-proposal startup on Windows CPU

Bonsai PTQ1_0 loaded its external MTP head, enabled speculative decoding
with a one-token proposal limit, and briefly opened the loopback port.
Available Windows commit fell from **8.324 GiB to 7.636 GiB**. The
existing **8 GiB** guard closed the Job before the collector could verify
the listener and send the 32-token sequence request. There were zero
generation requests and no draft acceptance or coding score.

| Measurement | Result |
|---|---:|
| System RAM available at admission | 6.741 GiB |
| Minimum sampled system RAM available | 6.150 GiB |
| Peak Job commit | 831.88 MiB |
| Job commit limit | 4 GiB |
| Checked hardware event inventory | Unchanged |

The collector reported a listener ownership failure as the guard closed
the process. The server log records a short-lived listener and successful
draft initialization. The owned process exited, the Job was empty, and
the Qwen4 and LFM3 admission watcher resumed. Ollama reported zero loaded
models when checked afterward.
[Measured startup and closure](2026-12-16-bonsai-one-proposal-startup.json)

For the next matched Bonsai pair, require **9.5 GiB available commit**
before review and launch, and keep the **8 GiB** stop. That gives startup
1.5 GiB of headroom against the observed 832 MiB Job peak and allows
some variation in app activity. Run plain and one proposal on the same
short request with streaming timing enabled. Once the collector has a
valid stream, compare both with the head-loaded, proposal-disabled
control and then the three-proposal profile. Compare correct source
answers and saved code in the separate coding cases.
[Timing capture and review](2026-12-16-bonsai-stream-draft-telemetry.md)
[Previous four-arm disposition](2026-12-15-bonsai-short-draft-counter-closeout.md)

## Plain control admission follow-up

Across **155 samples** the machine reached **8.692 GiB** available
commit, below the **9.5 GiB** entry threshold. The plain control
deferred before creating a native Job or sending a request. After it
closed, the replacement admission watcher verified sixteen records
from the closed scopes and retained the original order of Qwen4
followed by the weighted six-file LFM3 run.
[Exact admission and handoff](2026-12-16-bonsai-plain-admission-and-weighted-handoff.json)

A second plain-control window after the QAD seed grades reached **9.410
GiB** available commit and **7.166 GiB** available RAM across 151 samples.
It exited without a native request. The 9.5 GiB entry and 8 GiB stop
remain the matched Bonsai limits. The smaller LFM3 QAD four-source scope
then ran and closed in the same serial queue.
[Second admission receipt](2026-12-16-bonsai-plain-after-qad-admission.json)

The next plain-control window peaked at **9.322 GiB** available commit
and **6.486 GiB** available RAM across 173 samples. It sent zero requests.
Keep the plain, one-proposal, proposal-disabled and three-proposal
comparison open under the same 9.5 GiB entry and 8 GiB stop.
[Third admission receipt](2026-12-16-bonsai-plain-after-q4-inventory-admission.json)

The plain run later reached all **32 generated tokens** in **116.53 s**
with first visible text at **26.90 s**. Its finish reason was the
requested length cap, and its owned Job closed with unchanged tracked
Windows events. The telemetry run earns no coding grade. The initial
reservation and execution filenames had conflicted before earlier
requests could start. Separate files let the plain run complete and
kept the original **9.5 GiB** entry and **8 GiB** runtime commit limits.
[Plain native stream](2026-12-16-bonsai-plain-stream-native.json) · [Reservation recovery](2026-12-16-bonsai-reservation-recovery.json)

The next one-proposal run finished the same prefix in **104.32 s** and
accepted **15/15** drafts. First visible text took **33.20 s**. The raw
final text bytes matched the plain stream. Continue with the loaded
head and proposals blocked, then the three-proposal control.
[Measured pair](2026-12-16-bonsai-one-proposal-vs-plain.md)
