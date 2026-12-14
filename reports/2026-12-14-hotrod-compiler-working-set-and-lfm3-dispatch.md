# HotRod compiler memory tests and LFM3 dispatch

The retained `native_mmvq` PTX assembled into a **9,771,632-byte**
CUDA device image for `sm_86` in **41.11 s**. Windows read back the
assembler’s **128 MiB** working-set cap. Its peak Job commit was
**676.69 MiB** and the lowest system available RAM was **3.86 GiB**.
The device image is available for the next host-object verification.
The full HotRod build still has **100** Ninja steps.
[Exact receipts and artifact digest](2026-12-14-hotrod-compiler-working-set-and-lfm3-dispatch.json)

| Compiler trial | Observed result |
|---|---|
| Job-wide 320 MiB, current token | Windows error 1314 during Job setup |
| Job-wide 320 MiB, existing working-set privilege enabled only during setup | Same error before any compiler process started |
| Per-process 320 MiB on six verified Job members | Reached the assembler and saved complete PTX. Watchdog stopped at **2.86 GiB** available RAM. |
| Per-process 320 MiB with a planned 128 MiB assembler limit | Watchdog stopped in the device compiler at **2.40 GiB**, before the assembler began. |
| Assemble retained PTX, 128 MiB | Exited zero and produced a CUDA ELF image |

The per-process arm verified membership in the exact compiler Job,
read the settings back from Windows, then restored the supervisor’s
original token state. Every started Job closed. The system’s original
**3 GiB** running floor and **12 GiB** commit floor stayed in effect.
A working-set cap constrains resident pages. The separate commit
measurement still matters for admission.
[Windows working-set API](https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-setprocessworkingsetsizeex)
· [Job limits](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_limit_information)

CUDA 13.5’s driver dry run supplied the two assembler flags
`-arch=sm_86 -m64`. The separate invocation used the **24,785,468-byte**
PTX from the earlier run that had reached the assembler. The output
header and hash verify the device image. The isolated host-object
replay is staged with its exact host stubs, device image, flags, and
output names. Its first launch check yielded to the active LFM3 queue.
The Windows host object and native model endpoint still need verification.
[NVIDIA compiler phases](https://docs.nvidia.com/cuda/cuda-compiler-driver-nvcc/index.html)

## LFM3 execution

The QAD invoice-format observer recorded successive **5.706 GiB** and
**5.725 GiB** available-RAM samples and dispatched the first arm. The
request matched the frozen natural-language invoice packet and its
**1,200 s** deadline. First visible content arrived at **4.172 s**.
The request used all **3,072** output tokens and ended after
**273.203 s**. Its visible bytes matched the archived natural run
exactly. Both replies reached the length limit and lacked a valid
final two-file map. The owned engine closed cleanly. The generic
JSON arm began its own admission sampling, ahead of the typed map.
[Matched invoice plan and request hashes](2026-12-14-lfm3-qad-invoice-format-registration.json)

I trimmed only the idle lab-owned invoice observer’s working set.
Its measured residency fell from **50.13 MiB** to **6.04 MiB** after
12 seconds, while private commit stayed at **44.14 MiB**. System
available RAM briefly rose by **30.90 MiB**, then fell below the
starting reading. The next generic-arm admission sample was
**5.22 GiB**, below the **5.25 GiB** threshold. No process closed.
