# HotRod Qwen4 KV placement on Windows

HotRod's 128K INT8 `auto` policy selected host streaming for **304 of
332** recorded memory samples. At the other 28 samples, the same option
selected a fully GPU-resident attention state. The estimated attention
allocation changes from **483.40 MiB VRAM plus 1,320.01 MiB pinned RAM**
to **1,513.28 MiB VRAM**. Record the effective placement on every ranked
run. [Exact compiled replay](2026-12-14-hotrod-windows-kv-policy-replay.json)

| Format | Host streaming at 64K | Host streaming at 128K | 128K RAM threshold in `auto` | 128K streamed VRAM / pinned RAM | 128K fully resident VRAM |
|---|---:|---:|---:|---:|---:|
| FP16 | 308/332 | 0/332 | 5.00 GiB | 754.65 / 2,560.01 MiB | 2,753.28 MiB |
| INT8 | 332/332 | 304/332 | 3.79 GiB | 483.40 / 1,320.01 MiB | 1,513.28 MiB |
| K8V4 | 332/332 | 328/332 | 3.50 GiB | 417.78 / 1,020.01 MiB | 1,213.28 MiB |
| Q4_0 | 332/332 | 332/332 | 3.20 GiB | 352.15 / 720.01 MiB | 913.28 MiB |

The VRAM sizes include the ten attention states, their page and residency
maps, index storage, and a shared RoPE table. The estimates exclude the
30 recurrent states, weights, prefill workspace, and driver allocations.
Streamed sizes use 28,672 resident positions per attention layer, selected
for a reported 10 GiB card. The FP16 streamed figure uses the explicit
28,672-position control. The sampled FP16 `auto` requests all fell short of
its 128K host-memory threshold.

At 128K INT8, requesting **20,480** resident positions reduced the modeled
VRAM allocation a further **82.89 MiB**, to 400.51 MiB. Asking for 8,192
produced the same 20,480-position pool because the main attention layers
enforce that minimum. Both retain the full configured host copy. The real
Windows build disables growth of the pinned host allocation. Token
occupancy can grow inside that existing allocation.

The replay also returned an automatic streaming decision with zero free
VRAM. The sizing code uses the card's total VRAM for the resident position
count. In a separate control with `STRATA_KV_MAIN_OFF=1`, the automatic
decision still reported streaming while the layer planner selected full
VRAM residency. Record the effective state, unset the override for the
normal arm, and keep the weighted trial's independent RAM, commit, VRAM
and readiness checks.

The experiment compiled the actual policy, page planner and QSA size
calculation from HotRod `e7de63f`. Hardware queries returned the recorded
Windows counters. Both environment arms matched an independent calculation
across **2,823 configurations each**, including the exact host-memory
cutoff and one byte to each side. Geometry matched the installed Qwen4
metadata. Three bounded Windows Jobs exited empty. The initial combined
stdout/stderr log damaged some line boundaries. The corrected replay
disabled stdout buffering and repeated the same input bytes. No weights
loaded and no CUDA allocation was attempted.
[Source generator](../scripts/prepare_hotrod_kv_policy_witness.py)
· [Earlier payload-only sizing](2026-12-14-hotrod-qwen4-readiness-and-kv-budget.md)

Use **64K INT8 at 28,672 resident positions** as the first occupied HotRod
streaming reference after native 2K and 32K qualification. At 128K,
compare the same resident setting with fully resident INT8 when each fits.
Change KV precision at fixed context and resident positions to compare
INT8, K8V4 and Q4_0. Use the 20,480-position arm to measure the separate
transfer and latency trade-off. Reuse the verified cold, repeat, middle-edit
and omitted-history HTTP packets. Quality, throughput, pin success and
actual resident/committed memory still require the weighted runs.
[Frozen HTTP inputs](2026-12-14-hotrod-occupied-http-frontend.md)
