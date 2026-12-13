# Qwen3 0.6B · Q4 versus Q8 on six supplied instruction files

Both Q8 requests finished. Compared with archived Q4, the higher
precision corrected **zero of the six wrong facts**. Requesting a
schema improved output shape in both quantizations. Q8 with the schema
added one correct source attribution, for the cache-deletion rule.
It still gave an incorrect read inventory and absent-source citation.

| Quant and reply format | Correct facts | Grounded citations | Meets response schema | Passes full file-answer rubric | Wall time | Decode |
|---|---:|---:|---|---|---:|---:|
| Q4_K_M, free form | 3/9 | 0/8 | No | No | 27.61 s | 19.55 tok/s |
| Q4_K_M, schema-constrained | 3/9 | 0/8 | Yes | No | 31.91 s | 18.87 tok/s |
| Q8_0, free form | 3/9 | 0/8 | No | No | 42.44 s | 13.57 tok/s |
| Q8_0, schema-constrained | 3/9 | 1/8 | Yes | No | 38.06 s | 15.27 tok/s |

The two quantizations came from the same pinned publisher revision.
Only the GGUF path and the loopback alias changed in the launch
arguments. Each request rendered **1,605 input tokens** with the six
exact file bodies in the same positions. Both used a **384-token**
output budget, cold prompt state, thinking off, and a single 2K CPU
slot with q8_0 K and V. No tools were called by the harness. Q4 timings
come from an earlier Job. The wall-clock difference includes any
changes in available RAM and mapped-weight residency between Jobs.

The Q8 server admitted at **4.77 GiB** available RAM. It allocated
**119 MiB** of CPU KV, peaked at **0.750 GiB** sampled working set,
and saw **3.28 GiB** minimum available RAM during the Job. Both
requests closed, Windows stopping records were unchanged, and the
higher-priority observer resumed. Keep this small model as a fast
transport and formatting control. This pair gives no reason to
promote it for deciding which repository instruction takes precedence.

The separate read-only sample measured **4.50–4.63 GiB** available
before launch, including **3.95–3.97 GiB** standby. The five
verified observers and four matched shims held about
**111 MiB private resident** and **178 MiB combined working set**
including shared pages. At the best sampled point, private resident
memory was smaller than the gap to even the 4.75 GiB compact floor.
Windows already counts standby in available RAM. The experiment
left owner applications and cached pages in place. [Windows memory accounting](https://learn.microsoft.com/windows/win32/api/sysinfoapi/ns-sysinfoapi-memorystatusex)

[Exact responses, grades and memory](2026-12-13-qwen3-q8-2k-matched-final-native.json)
· [Matched profile and admission controls](2026-12-13-qwen3-q8-2k-matched-final-registration.json)
· [Windows counter samples](2026-12-13-matched-quant-ram-ownership-samples.json)
