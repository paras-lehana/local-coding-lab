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
limit unresolved. A second scope uses an **896 MiB** cap and waits for
enough system headroom. There is also a verified one-link dry run for a
separate executable that delays cuBLAS until the first call. It uses the
same compiled objects and leaves the first executable available for
comparison. [Windows commitment-limit status](https://learn.microsoft.com/openspecs/windows_protocols/ms-erref/596a1078-e883-4972-9bbc-49e60bebca55) · [MSVC delay-load linking](https://learn.microsoft.com/en-us/cpp/build/reference/linker-support-for-delay-loaded-dlls)

LFM3 still has launch priority. Its sample at the archive checkpoint
was **3.27 GiB** available RAM against **5.25 GiB** required. Model
quality and engine performance still require matched native results.
