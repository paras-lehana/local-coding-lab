# Compact event pilot during LFM3 admission

The weighted queue kept LFM3 Q4 inventory and worker-pool coding first,
followed by HotRod. A separate observer can borrow a short prelaunch
interval for the **Qwen3 0.6B Q8 CPU** event-reconciliation case. It has the
same frozen prompt, 2K slot, 1,024-token output cap, 90-second case limit,
and 180-second native Job limit as the first compact pilot.
[Pinned registration](2026-12-14-event-pilot-lfm3-window-registration.json)
· [Original event preflight](2026-12-14-event-reconciliation-fixture-preflight.json)

The compact load floor remains 4.25 GiB. Starting the worker still requires
the additional 192 MiB, for **4.4375 GiB available RAM**, plus **13 GiB
available commit** and **12.5 GiB free on E:**. Two consecutive checks
within the compact window must pass. The upper bound is 4.875 GiB, below
LFM3's 5.25 GiB entry floor. The observer also checks for recent LFM3
telemetry, exact process identity and zero weighted child activity. It
yields if a higher-priority marker appears. Bolt's earlier observation
contained 31 samples that fit the compact memory and disk window. Its
longest streak was six samples, and its last qualifying sample was at
20:42 IST. The original event pilot's peak was 4.32 GiB and it made no
model request.
[Earlier compact closeout](2026-12-14-sync-planner-fixture-and-event-pilot-closeout.json)

Five authored controls checked higher-priority admission, runway and stale
telemetry. Two more checked restoration of a paused observer and preservation
of an already-running one. A disposable Windows process then produced
three heartbeats, stopped producing them under an exact pause, and
resumed after a simulated change in priority. The owned Windows Job closed
at 54.21 MiB peak. Its first setup attempt lacked the lab's Python packages.
The corrected test used the lab environment for orchestration and the base
interpreter for the disposable child.

At **22:34 IST**, the compact observer had checked **67 samples**, with a
**3.93 GiB** RAM peak and zero admissions. LFM3's first coding arm was still
waiting at its original floor, and HotRod's successor was live. These are
admission and safety results. The next native reply still needs complete
delivery and isolated behavior grading before any score changes.
