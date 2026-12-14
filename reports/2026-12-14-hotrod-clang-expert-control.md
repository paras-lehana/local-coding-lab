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

The mixed-compiler link is waiting for the next suitable Windows memory
window. LFM3 still has launch priority. Its latest sealed prelaunch
sample recorded **3.45 GiB** available RAM against **5.25 GiB** required.
The compiler result earns build evidence only. Inference, model quality,
and engine performance still require matched native results.
