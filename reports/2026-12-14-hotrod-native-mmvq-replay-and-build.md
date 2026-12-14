# HotRod's replayed Windows CUDA object

The retained `sm_86` device image is now in a verified Windows x86-64
COFF object. The host replay finished in **9.328 s** with at least
**4.33 GiB** of available system RAM. An independent byte scan found the
entire **9,771,632-byte** image at byte **517,727** in `.nv_fatbin` and
matched its SHA-256 to the assembler output. The complete object is
**15,602,220 bytes**. [Hashes and Job receipts](2026-12-14-hotrod-native-mmvq-replay-and-build.json)

## Build comparison

| Step | Result |
|---|---|
| Original Ninja graph | Verified its original SHA-256. It initially had 100 pending targets. |
| Alternate graph | The static library consumes the verified object. Its dry run initially had 99 pending targets. |
| First alternate build | Completed 14 targets. Its Job closed after Windows returned error 5 while setting one `ptxas.exe` working-set limit. The alternate dry run then had 85 targets. |
| Resumed alternate build | Started in a new Job after verifying the previous closure and both graphs. The sealed log reached target **21/85**. The supervisor checks short-lived compiler exits using the same process handle. |

The alternate manifest lets the Windows build reuse a verified device
image and host object. It avoids rerunning the full `native_mmvq` compiler
invocation that exceeded the measured RAM budget. The static library and
executable still need a completed build and link check. The pinned
program handles `--version` and `--families` before its main CUDA setup.
Those checks can establish the executable identity and advertised Qwen4
family before a separately admitted model load. [NVIDIA compiler phases](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/index.html) · [Ninja inputs and dependencies](https://ninja-build.org/manual.html#ref_dependencies)

The resumed Job treats a single per-process cap refusal as a recorded
diagnostic. Its enforced system stop floors remain **3 GiB** available
RAM, **12 GiB** available commit and **12.5 GiB** free on E:. It also
yields to LFM3 at the first qualifying sample or the exact dispatch
marker. The first attempt had inferred native launch from a process-tree
observation during an earlier preflight. The dispatch marker is the
current check and is written before engine launch.

## Inference and rank

This checkpoint contains zero HotRod inference requests. LFM3's next
generic JSON invoice arm was still waiting for **5.25 GiB** available
RAM. Its natural-language predecessor reproduced the archived
output limit and closed its engine. The current measured coding leaders
come from the previous runnable configurations. [LFM3 registration](2026-12-14-lfm3-qad-invoice-format-registration.json) · [Measured ranks and article decisions](../docs/tasks/2026-12-11-december-article-review/2026-12-13-article-decisions-and-current-ranks.md)
