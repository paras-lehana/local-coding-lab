# Precompiled Python grading on the Windows workstation

Locally precompiling the pinned Python 3.12 WASM module reduced the grader's sampled peak working set from about **295 MiB to 111 MiB**. Both packets produced the same stdout and stderr bytes as the just-in-time runs and the original CSV grading archive. The native queue was sampling available RAM during the comparison.

| Identical packet | JIT wall time | Precompiled wall time | JIT peak | Precompiled peak |
|---|---:|---:|---:|---:|
| Three authored streaming CSV controls | 3.453 s | 0.813 s | 294.97 MiB | 110.85 MiB |
| Archived Qwen4 Q4 high/512 CSV reply | 3.453 s | 0.938 s | 295.08 MiB | 110.87 MiB |

The one-time compile took **2.687 s** and peaked at **294.49 MiB**. The retained local artifact is **52,740,488 bytes**. The original build omitted epoch interruption instrumentation and the runtime rejected it before evaluating the packet. Enabling `-W epoch-interruption=y` explicitly in both the compile and the run preserved the 8-second guest timeout. The incompatible 52,052,272-byte artifact was removed after recording its hash and rejection receipt. [Wasmtime precompilation documentation](https://docs.wasmtime.dev/examples-pre-compiling-wasm.html)

Use the pinned Wasmtime binary and Python module as compile inputs. Verify the resulting artifact hash before each run with `--allow-precompiled`. The grader supplies model source as guest input under the existing limits, with no mounts, inherited environment or network. WASM fuel remains 3.9 billion and guest linear memory remains 128 MiB. The workstation retains its 3 GiB available-RAM stop and the native queue retains priority. Recompile when changing the Wasmtime version or relevant compiler flags. [Wasmtime release compatibility](https://docs.wasmtime.dev/stability-release.html#patch-versions)

[Runtime options, hashes and four run receipts](2026-12-14-wasmtime-python-aot-qualification.json) · [Original CSV implementation verdicts](2026-12-14-archived-csv-long-streams-wasi.md)
