# Dependency resolution at realistic graph depth

[The paired graph replay](2026-12-18-builds-and-schedules.md)
adds six depth results and compares every prior answer on all
directed three-task graphs without self-loops in six forms.

**Follow-up.** The two initially unscored Gemma cases subsequently passed.
Gemma finished at **2/4** and all seventeen replies have complete verdicts.
The table below records the original supplemental review.
[Recovered cases and updated total](2026-12-14-gemma-dependency-depth-recovery.md)

Qwen4 35B Q4 high passed all four additional dependency cases.
Qwen3 4B Instruct Q6 handled the 1,250-task chain, Unicode ordering and
the disconnected cycle. It raised a false cycle when duplicate
prerequisites appeared on the wide acyclic graph. Coder 7B Q4 raised
`RecursionError` on the long chain. [Exact archived results](2026-12-14-dependency-scale-archive.json)

| Deployment | Original frozen | 1,250-task chain | Duplicate edges and frontier | Unicode and implied nodes | Disconnected cycle | Full cases |
|---|---:|---|---|---|---|---:|
| Qwen4 35B Q4 experts4 high | 64/64 | Pass | Pass | Pass | Pass | 4/4 |
| Qwen3 4B Instruct 2507 Q6 | 63/64 | Pass | ValueError | Pass | Pass | 3/4 |
| Gemma 3 4B QAT Q4_0 GPU35 | 54/64 | Unscored | ValueError | Wrong result | Unscored | 0/2 measured |
| Qwen3 1.7B Q6 GPU16K cap 512 | 53/64 | ValueError | ValueError | ValueError | Pass | 1/4 |
| Qwen3.5 2B Q6 GPU25 | 53/64 | ValueError | ValueError | ValueError | Pass | 1/4 |
| Dhir 2B Q4 no repack | 49/64 | ValueError | ValueError | ValueError | Pass | 1/4 |
| Qwen2.5-Coder 7B Q4 GPU5 | 49/64 | RecursionError | Wrong result | Wrong result | RecursionError | 0/4 |
| LFM2.5 1.2B Q6 CPU | 49/64 | ValueError | ValueError | ValueError | Pass | 1/4 |
| Dhir 2B Q4 stock repack | 37/64 | UnboundLocalError | ValueError | ValueError | UnboundLocalError | 0/4 |
| Qwen3 8B Q4 GPU37 | 12/64 | ValueError | AttributeError | AttributeError | Pass | 1/4 |
| Qwen3 1.7B Q6 GPU16K off | 7/64 | KeyError | KeyError | KeyError | KeyError | 0/4 |
| Qwen3.5 4B Q6 CPU4K | 1/64 | TypeError | TypeError | TypeError | TypeError | 0/4 |
| Qwen3.5 4B Q6 GPU33 | 1/64 | TypeError | TypeError | TypeError | TypeError | 0/4 |
| Phi-4-mini Q6 CPU initial | 1/64 | RecursionError | KeyError | KeyError | RecursionError | 0/4 |
| Phi-4-mini Q6 CPU follow-up | 1/64 | RecursionError | KeyError | KeyError | RecursionError | 0/4 |
| Qwen3.5 0.8B Q8 CPU | 0/64 | AttributeError | AttributeError | AttributeError | AttributeError | 0/4 |
| Qwen2.5-Coder 14B Q4 CPU | 0/64 | TypeError | TypeError | TypeError | TypeError | 0/4 |

The four fixed cases test deep dependencies, priorities after a task
unlocks, Python's lexicographic Unicode order, and a cycle alongside a
long acyclic path. A complete case requires the expected order or
exception and the original input mapping and lists. The authored
iterative resolver passed all four. The authored recursive resolver
raised a recursion-depth error and failed the frontier case.
[Reusable exact fixture](../benchmarks/checks/coding-v1/dag_scale.py)

**16 of 17** original replies have complete supplemental verdicts.
Gemma 3 4B QAT failed both cases with clean guest exits. Its two deep
cases exhausted the guest's fuel allowance and remain unscored.

The original guest used 1.3 billion Wasmtime fuel units. The isolated
depth recovery dispatched 6 additional cases at 3.9 billion units
under the same eight-second guest and 128 MiB memory limits. That arm
recovered both Phi-4-mini replies. The final 7.8-billion-fuel arm ended
below the required available RAM without launching a guest.
The original guest exits, requests, selected sources, frozen coding
grades and format results are preserved. This work made zero new model requests.
[Original 17 deployment grades](2026-12-13-archived-python-dependency-and-scheduling.md)
