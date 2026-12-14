# LFM3 Q6 file-grounding window during stock Qwen4 lookup admission

The LFM3 observer sampled **139** times from 17:37 to 17:51 IST.
Available RAM peaked at **4.40 GiB** against its **5.0 GiB** entry floor.
It closed when stock Qwen4 had less than the required **27 minutes**
left in its admission window. No LFM3 Job or inference request started.
Stock Qwen4 was still live and childless at closeout, with no admission
marker and a **7 GiB** first-entry RAM floor.

| Control | Setting |
| --- | --- |
| Weighted file case | LiquidAI LFM3-1.7B Q6_K, 8K CPU, f16 K/V, 1 GiB working-set ceiling |
| Source delivery | Original eager-three-tool opening, six expected file reads |
| Admission | Two consecutive samples with 5 to under 6 GiB RAM, 12 GiB commit, 1,024 MiB free VRAM and 12.5 GiB free on E: |
| Deadlines | 1,200 seconds for the case and 1,500 seconds for the owned Job |
| Rechecked before sampling | Seven prelaunch controls, five admission boundaries and the authored replay of all six reads |

The first Windows Node staging retry stopped at the disk reserve.
Lossless compression of three inactive Strata binaries recovered
**38.07 MiB**. Compressing a fourth inactive binary, the stock b13005
CUDA DLL, recovered **9.20 MiB** more. All four kept their original
hashes. With that space, the exact Node runtime fit in a single
temporary file and the draft replay completed. Four AppContainer
processes ran for isolation, calibration and grading. The staging
file was released after the replay.

Keep the weighted queue in order **stock Qwen4**, **HotRod**, then
**Bolt 74B vision**. Keep the LFM3 file case and its eight registered
inventory and worker-pool comparisons available for a fresh window.

[Exact admission and storage evidence](2026-12-14-lfm3-q6-stock-ple-window.json) ·
[Saved Q4 draft grades in Windows Node](2026-12-14-lfm3-worker-pool-draft-windows-node.md)
