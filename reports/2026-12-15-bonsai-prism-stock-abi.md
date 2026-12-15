# Bonsai 2.5 · Prism Windows DLL compatibility control

The shipped Prism b12303 `ggml-base.dll` has **712 named exports**.
The three other DLLs in the dry CPU closure import **352 distinct names**
from it. The stock library resolves every required name. I verified the
four exact binaries against the previous dry probe and the release
manifest, and read their symbol tables from disk with the pinned MSVC
linker. All four inspection Jobs closed cleanly.
[Exact stock and control receipts](2026-12-15-bonsai-prism-stock-abi.json)

| Importing DLL | Required names | Missing on Prism stock | Missing on Qwen4 experimental DLL |
|---|---:|---:|---:|
| `ggml.dll` | 9 | 0 | 0 |
| `ggml-cpu-x64.dll` | 70 | 0 | 4 |
| `llama.dll` | 307 | 0 | 3 |
| Distinct total | 352 | 0 | 7 |

The sealed export listing from the Qwen4 b13016 scheduler experiment
exposes 699 names and is missing four Prism quantizer functions and three
gated-delta functions required by the Bonsai runtime. The missing
quantizers include the PTQ1_0 reference quantizer. Use a separate build
from the exact Prism revision for Bonsai. [Qwen4 candidate and provenance](2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

## Reproduce the symbol check

1. Generate export tables with `link.exe /dump /nologo /exports ggml-base.dll`
   for both the stock and candidate builds. Use
   `link.exe /dump /nologo /imports:ggml-base.dll <importing-dll>` for the
   pinned release's three dependent DLLs.
2. Run the [symbol verifier](../experiments/cpu-memory/check-ggml-windows-abi.py)
   with `--exports <candidate-dump>`, `--reference-exports <stock-dump>` and
   one `--imports <dll-name> <import-dump>` argument per dependent DLL.
   The reference is the unmodified build made with the same toolchain as
   the candidate. The three import listings come from the deployed CPU
   closure the candidate is meant to work with.
3. Verify binary dependencies and execute the small arithmetic controls
   after both rebuilt DLLs exist. Export names and ordinals check linker
   compatibility. Graph behavior and weight loading have their own tests.
   [Microsoft PE documentation](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format#the-idata-section)

The verifier accepted the exact stock tables and rejected four controls:
a missing name, a changed ordinal, an unsupported forwarded export, and
the archived Qwen4 scheduler DLL listing. No model request ran in this
control. The Bonsai build and weighted comparison remain pending.
[Next experiment](2026-12-15-bonsai-prism-compact-scheduler-preflight.md#remaining-run-order)
