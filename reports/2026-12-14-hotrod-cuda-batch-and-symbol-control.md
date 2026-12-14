# HotRod's CUDA helper and remaining Windows host build

The independent CUDA batch completed **21** targets in **503.16 s**.
The Windows Job exited zero and linked an **8,072,192-byte**
`strata_kq.dll`. A separate header check verified the x86-64 DLL and
recorded its SHA-256. The next four independent targets passed in
**53.39 s**. The release builds of `prefill.cpp`, `verify.cpp` and
`generate.cpp` also passed individually. Only `expert_source.cpp` and
four dependent link steps remain in the alternate graph.
[Exact jobs, compiler plans and artifact digests](2026-12-14-hotrod-cuda-batch-and-symbol-control.json)

| `expert_source.cpp` diagnostic | Wall time | Observed result |
|---|---:|---|
| `/O2 /Ob2` with `/Zi` removed | 8.41 s | Stopped at **11.91 GiB** available commit |
| `/O2 /Ob1` with debug symbols still off | 9.55 s | Stopped at the same **12 GiB** floor |
| Frozen source preprocessing with `/P` | 4.12 s | Produced **7,772,835 bytes**, using **95.88 MiB** peak Job commit |
| Compile the retained preprocessed input | 8.41 s | Stopped at the **12 GiB** floor before emitting an object |
| `/Od /Ob0` with debug symbols off | 8.45 s | Stopped at the **12 GiB** floor before emitting an object |

Preprocessing fits this window. The stage that compiles the expanded
source still reaches the commit guard. The interrupted trials cannot
establish how much commit a completed build needs. The release build
observer started watching for two samples with **13.6 GiB** available
commit. The **12 GiB** running limit and LFM3 launch priority still apply.
[MSVC debug information](https://learn.microsoft.com/en-us/cpp/build/reference/z7-zi-zi-debug-information-format) · [Inline expansion options](https://learn.microsoft.com/en-us/cpp/build/reference/ob-inline-function-expansion) · [Preprocessing behavior](https://learn.microsoft.com/en-us/cpp/build/reference/p-preprocess-to-a-file) · [Optimization-off flag](https://learn.microsoft.com/en-us/cpp/build/reference/od-disable-debug)

The last LFM3 generic-invoice sample at the sealed checkpoint was
**5.21 GiB** available RAM against **5.25 GiB** required. Four of **269**
samples met the per-sample gate and the runner still had no dispatch
marker. None of the Windows compiler or linker stages sent a
model request. [The matched invoice-format plan](2026-12-14-lfm3-qad-invoice-format-registration.json)
