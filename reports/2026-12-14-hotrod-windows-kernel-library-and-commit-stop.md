# HotRod kernel library and Windows commit limit

The alternate Windows build linked `strata_kernels.lib`. The file is
**60,997,090 bytes**. A separate reader parsed its **57** archive
members and verified the full **15,602,220-byte** replayed object at
byte **42,844,566**. Its SHA-256 is identical to the independently
verified host object. [Exact archive and Job receipts](2026-12-14-hotrod-windows-kernel-library-and-commit-stop.json) · [Windows COFF archive format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format#archive-library-file-format)

The resumed build completed **28** targets in **581.55 s**, including the
kernel archive and `ggml-cpu.lib`. A Windows Job closed the build when
available commit fell to **11.89 GiB**. Physical availability at that
sample was **4.15 GiB**. The Job peaked at **1.34 GiB** of commit, with
**1.28 GiB** in the observed `cl.exe` process. The per-process limit
controls returned zero refusals in that pass. [Original replay and build procedure](2026-12-14-hotrod-native-mmvq-replay-and-build.md)

| Build path | Pending targets after the stop |
|---|---:|
| Alternate manifest with the verified object | 57 |
| Original manifest | 59 |

## Independent compiler batches

| Batch | Completed targets | Wall time | Peak Job commit | Alternate targets left |
|---|---:|---:|---:|---:|
| First six independent C++ files | 6 | 17.30 s | 267.83 MiB | 51 |
| Other pending C++ files at most 64 KiB | 18 | 44.70 s | 255.73 MiB | 33 |

Both Jobs exited zero and passed the closure check. They kept the original
release commands, **3 GiB** available RAM, **12 GiB** available commit and
**12.5 GiB** disk stop floors. The first admission wait used the full
build's disk allowance and ended before launch. The bounded six-object
plan reserved **256 MiB** above the same disk floor and ran. A third Job
admitted **21** independent CUDA and library targets after verifying the
second C++ Job's closure. [Bounded batch plans and exact results](2026-12-14-hotrod-windows-kernel-library-and-commit-stop.json)

The first unresolved C++ target is `expert_source.cpp`. Its recorded
command uses `/O2 /Ob2 /Zi`. The original and alternate manifests stay
hash-pinned. Building the independent targets leaves the large file
ready for a new commit window. `/Ob1` is a possible separately labelled
compiler control
if the same target keeps hitting the guard. Its effect on peak commit and
runtime has yet to be measured. [MSVC inline expansion options](https://learn.microsoft.com/en-us/cpp/build/reference/ob-inline-function-expansion)

The archive proof covers linked object bytes. The full executable,
model load, and end-to-end coding comparison remain pending. LFM3's
generic JSON invoice arm retains first claim on the next qualifying
native inference window.
