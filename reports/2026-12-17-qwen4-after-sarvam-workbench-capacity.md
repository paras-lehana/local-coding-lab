# Qwen4 changed-rule Continue admission after Sarvam

The dedicated VS Code workbench opened, and the renderer confirmed the
correct local model and a visible Continue composer. The backend declined
to load before sending any model requests. Available physical RAM was
**6.26 GiB** against the existing **7.00 GiB** floor. Available Windows
commit was **10.95 GiB** against the **12.00 GiB** floor. The owned window
closed and all ten initial fixture files matched their original hashes.
[Workbench, guard and cleanup receipts](2026-12-17-qwen4-after-sarvam-workbench-capacity.json)

| Sample point | Available RAM | Available commit | Free VRAM |
|---|---:|---:|---:|
| Two samples selecting the 1 GiB profile | 7.20–7.62 GiB | 12.34–12.84 GiB | 6,245–6,246 MiB |
| Native entry check with the workbench open | 6.26 GiB | 10.95 GiB | 6,142 MiB |
| Two samples after closing the owned workbench | 6.59–6.74 GiB | 11.81–11.98 GiB | 6,241 MiB |

The three points measure system-wide available memory with the desktop
applications open. The latter two samples showed recovery after the
window closed. A dedicated process-private sample was unavailable in
this run. The earlier Qwen4 saved edit remains independently graded at
6/6. The held-out changed-rule reread and second accepted save stay in
the queue. The next run proceeds with Sarvam's admitted compact profile.
[Earlier saved edit and outstanding reread](2026-12-17-qwen4-reread-and-two-save-budget.json) ·
[Next Sarvam tasks](../docs/model-research/2026-12-11/sarvam-30b-iq2-m-indic.md#official-q4_k_m-next-precision-check)
