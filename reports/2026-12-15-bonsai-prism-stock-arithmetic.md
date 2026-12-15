# Bonsai 2.5 · Prism stock scheduler arithmetic and patch syntax

The shipped Prism b12303 CPU runtime passed **16 scheduler arithmetic and
graph-reset checks**. Both flag values passed the same four single-copy
graphs and four parallel-copy graphs and produced identical execution
logs. These results establish the stock reference for the experimental
Prism build. [Machine-readable evidence](2026-12-15-bonsai-prism-stock-arithmetic.json)

| Prism control | Result | Peak Windows Job commit |
|---|---:|---:|
| Installed stock DLL, `GGML_LAB_COMPACT_CPU_SCHED=0` | 8/8 graphs | 6.36 MiB |
| Installed stock DLL, `GGML_LAB_COMPACT_CPU_SCHED=1` | 8/8 graphs | 6.37 MiB |
| Original scheduler source, MSVC `/Zs` | Passed | 60.22 MiB |
| Patched scheduler source, MSVC `/Zs` | Passed | 59.91 MiB |

The [existing arithmetic probe](../experiments/cpu-memory/ggml-single-cpu-scheduler-smoke.cpp)
was originally built for the Qwen4 comparison. Its 22 required
GGML symbols all resolve in Prism. Before running it, I checked the
matching declarations in both pinned header sets, the `ggml_init_params`
field sequence and the three enum constants used by the probe. The
isolated runtime used the stock Prism base, registry and CPU backend
DLLs. Each case built an F32 view,
scaled it, added an independently supplied right operand and checked
every resulting element after allocating a fresh graph. Both runs
checked 836 elements in total. [Prism release symbol evidence](2026-12-15-bonsai-prism-stock-abi.md)
· [Earlier Qwen4 arithmetic control](2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

I also ran MSVC syntax checks on the exact stock and patched
`ggml-backend.cpp` files with the shared-library and backend flags used
by the planned build. The compiler performed syntax checking only. All
symbol, graph and syntax Jobs closed normally. The linked candidate DLL,
dry target-and-draft comparison and weighted generation remain pending.
The stock and Qwen3 Q8 observers keep their original admission limits.
[Matched build and benchmark order](2026-12-15-bonsai-prism-compact-scheduler-preflight.md#remaining-run-order)
