# Portable Clang control for HotRod on Windows

Clang **23.1.7** compiled the one remaining HotRod source file as an
x86-64 Windows COFF object. The compiler and ABI witness Job took
**17.08 s** and peaked at **403.57 MiB** of commit. The **1,481,653-byte**
object has **3,277** sections. The MSVC linker was used for the ABI
witness executable, which passed a call that changes a shared C++
`std::vector<int>` across the compiler boundary.
[Exact artifact and Job receipts](2026-12-14-hotrod-clang-expert-control.json)

The pinned portable release archive was **190,692,164 bytes**. The lab
extracted only **327** compiler, DLL, and header files into its build
directory. The control uses Clang's MSVC driver and Windows target with
the installed Visual Studio headers and runtime, and retains `/O2 /Ob2`.
The initial ABI probe successfully compiled and linked. Its relative
launch failed in the Windows command environment. The absolute launch
then ran that same executable successfully before compiling the real
source. [Portable release](https://github.com/mstorsjo/llvm-mingw/releases/tag/20261202) · [Clang's MSVC interface](https://clang.llvm.org/docs/UsersManual.html#clang-cl)

The independent Ninja manifest replaces only the remaining host
source's object input. Its dry run shows four link steps. The original
Ninja manifest and the CUDA-replay variant kept their exact hashes.
I closed the verified idle MSVC admission watcher before handing off
the link window. It had no admitted compiler Job and held **26.31 MiB**
resident and **16.07 MiB** private commit. Owner applications stayed open.

## Static libraries linked

The full link window expired before launch. A separate **256 MiB** Job
linked `strata_engine.lib`, `strata_prefill.lib`, and `strata_qwen35.lib`
in **3.70 s**, peaking at **91.56 MiB** of commit. An independent archive
read found the full Clang object in `strata_engine.lib` and matched its
SHA-256. The executable link then completed in **4.74 s** under a
**512 MiB** Job cap. It produced a **67,411,456-byte** x86-64 PE and
left zero pending targets in the mixed-compiler graph.
[Static archive receipts and exact member](2026-12-14-hotrod-clang-static-links.json)

## Windows startup check

The first metadata-only launch exited with `0xC000012D` under a
**384 MiB** Job cap before producing version or family output.
The PE imports `cublas64_13.dll`, which in turn imports the pinned
**499,102,832-byte** `cublasLt64_13.dll`. This identifies a large loader
dependency. The trace establishes a commit refusal and leaves the specific
limit unresolved. The **896 MiB** retry window expired before launch.
[Windows commitment-limit status](https://learn.microsoft.com/openspecs/windows_protocols/ms-erref/596a1078-e883-4972-9bbc-49e60bebca55)

A separate executable linked the same compiled objects and moved cuBLAS
to its PE delay-load table. It returned `strata 0.1.45` and
`qwen4exp qwen35moe` under the original **384 MiB** Job cap. Both flags
finished in **0.281 s** with **15.66 MiB** peak Job commit. The original
executable retains its recorded hash for comparison. [MSVC delay-load linking](https://learn.microsoft.com/en-us/cpp/build/reference/linker-support-for-delay-loaded-dlls) · [Verified startup and frozen prompt](2026-12-14-hotrod-windows-startup-delay-load.json)

The first Qwen4 diagnostic has a frozen **28-token** chat prompt rendered
from the installed pack and an expected literal `READY`. Its plan holds
the direct GGUF layout, one GPU, **2,048** context positions, greedy
decoding and drafting off. The model load requires its own GPU and
memory qualification after the LFM3 queue. The latest LFM3 snapshot had
**3.60 GiB** available RAM against **5.25 GiB** required.

The initial launch command has since been superseded. The corrected
serve flags passed the Windows parser, and the production CPU reader
verified all expert routes.
[Current native command and layout](2026-12-14-hotrod-native-command-qualification.md)
