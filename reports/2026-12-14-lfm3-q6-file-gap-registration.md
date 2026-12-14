# LFM3 Q6 file-grounding window during Qwen4 admission

**Follow-up.** The first early observer ended with zero model requests.
The live replacement checks temporary telemetry again and can use
a second prelaunch window after verified first-arm deferral.
[Replacement registration and controls](2026-12-14-build-storage-recovery-and-gap-repoll.md)

A separate live observer watches for **5.0 to under 6.0 GiB** of available
RAM. It can use that window to run the previously reviewed **LFM3 Q6
eager-3** file-grounding case. The active Qwen4 comparison needs **10 GiB**.
The LFM3 case uses an earlier reviewed Q6 artifact and the exact opening
request, with **1.0 GiB** working-set ceiling, **8K** CPU context and
f16 K/V. Its original **1,200-second** request deadline stays fixed.
The owned Job has a **1,500-second** limit for readiness, the request
and cleanup.

The regular Qwen4 and LFM3 queues stay registered. The short lane needs
two qualifying samples, **12 GiB** available commit, **1,024 MiB** free
VRAM for host headroom and the **12.5 GiB** disk reserve. A fresh check
runs before the Job is created. The existing **3 GiB** running RAM stop
and the complete hardware-event history remain in force.

The short lane can take a turn while the exact Qwen4 observer is still
childless and prelaunch, with at least **27 minutes** left in that
admission window. It temporarily pauses only that lab observer. It
returns the slot after the owned LFM3 Job closes. The separate watchdog
provides recovery if the coordinator exits. A cancellation before the
LFM3 worker claims the slot restores Qwen4 immediately.

The boundary probe accepted the exact lower limit and rejected four
out-of-range samples. The authored file-grounding capture reproduced
the exact opening request and all six requested reads. Ten additional
handoff controls included a real suspend/resume of an isolated test
process and refusal to accept an unclosed native Job. Registration
confirmed both real observers were live with **3.36 GiB** available.
The worker setup was also rehearsed with a simulated drop to 4.99 GiB
at final admission. It preserved the exact review and stopped before
creating a native Job. No native request was made and Qwen4 remained running during validation.

[Exact registration and tests](2026-12-14-lfm3-q6-file-gap-registration.json) ·
[Original Q6 prelaunch deferral](2026-12-13-lfm3-q6-ws1-after-trim-admission-closeout.json)
