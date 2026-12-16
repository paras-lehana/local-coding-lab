# Strata 0.2.32 Windows Qwen4 release and storage check

Verified the Ed25519 signature on release feed 157 and rejected an altered
feed. Seven files from the release commit match their Git blob IDs. The
Control release is **0.1.82**, and the Qwen4 engine is **0.1.81**.
The signed CUDA 13 Qwen4 package supports **SM86** and requires NVIDIA
driver **580.65**. The RTX 3080's installed driver reports **621.47**.
The package archive is named `strata-q4-lite-...`. Its current Control
source selects `strata.exe` for the Qwen4 geometry package on CUDA.

| Verified source case | Program |
|---|---|
| Fresh Compact, Balanced or Ultra on NVIDIA | `strata.exe` |
| Compact on NVIDIA with the old force-lite environment variable alone | `strata.exe` |
| A saved NVIDIA run still marked as using the old executable before migration | `strata-q4-lite.exe` |
| Default Compact on AMD | `strata-q4-lite.exe` |

Eight routing cases and both sides of the storage boundary passed. The
staged files contain source and release metadata. A native run still needs
the actual executable and weight package.

## Storage on E

The lab model folders had no matching Compact v2, Compact v3 or shared Q4
lookup artifact by name or exact byte size. E had **12.73 GiB**
available during the check. Retaining the CUDA 13 Qwen4 and Control
archives and their unpacked files needs **1.49 GiB**.
Strata estimates **3.45 GiB**
for conversion outputs with vision and drafting disabled.

| First text-only arm | Existing model payload to download | Free space for fresh staging | Shortfall at check |
|---|---:|---:|---:|
| Compact v2 + Q4 lookup | 21.43 GiB | **38.87 GiB** | 26.14 GiB |
| Compact v3 + Q4 lookup | 24.94 GiB | **42.38 GiB** | 29.66 GiB |

The figures use staged archives, unpacked runtime files, text weights,
source-estimated conversion space and the existing 12.5 GiB lab reserve.
The reserve covers Strata's own 5 GB headroom. Sidecars and any extra
temporary files need separate accounting. If an exact existing lookup or
engine is recovered, deduct its verified reusable bytes before deciding
on the next transfer.

Run one short text-only request with drafting off on the smallest admitted
tier first. Then compare cold starts, exact repeats and a changed middle
rule. Time to visible text and a correct saved change matter alongside
decode throughput. Only add MTP or DFlash2 after the exact route passes.

[Verified feed, packages, driver and route controls](2026-12-16-strata-232-windows-route-and-storage.json)
· [Strata 0.2.32 release](https://github.com/Niko1221/Strata/releases/tag/v0.2.32)
· [Pinned route source](https://github.com/Niko1221/Strata/blob/5b5df5c206da229f3b68069034b8f85d7eff482b/terminal/strata_control/qwen4_family.py)
