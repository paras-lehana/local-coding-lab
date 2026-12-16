# Qwen3 0.6B Q8_0 with F16 and Q8 CPU cache on six instruction files

**F16 K/V recovered zero additional facts or citations.** Both cache
formats produced 3/9 facts on both inputs. The schema improved formatting
and recovered one citation in both formats. With F16, the original output
matched the Q8 run byte for byte. The schema-constrained text changed and
scored the same.

| Reply | Q8 facts and citations | F16 facts and citations | Q8 wall time | F16 wall time |
|---|---:|---:|---:|---:|
| Free form | 3/9 and 0/8 | 3/9 and 0/8 | 42.44 s | 55.69 s |
| JSON schema | 3/9 and 1/8 | 3/9 and 1/8 | 38.06 s | 75.73 s |

Both requests used the same Q8_0 weights, 1,605 rendered input tokens and
384-token output allowance. The b13016 Windows CPU server used one 2K slot,
disabled thinking and verified all six supplied file bodies. The pairs
had identical decoded request content and template renders. No tool
calls were executed. This fixture measures interpreting supplied instructions.
The live code-edit benchmark covers actual discovery, rereading and saving.

The reserved CPU KV arena was **224 MiB with F16** and **119 MiB with Q8**.
The model reached the same **0.75 GiB working-set cap** in both runs.
Observed F16 decode was **4.65–4.73 tok/s**, versus **13.57–15.27 tok/s**
in the earlier Q8 run. The controls were run in separate Windows Jobs.
Host memory, page residency and load could affect the observed timing.
Both replies finished and the F16 Job closed with unchanged monitored
Windows events.

For this model and fixture, the results support retaining Q8 K/V. The
earlier inventory benchmark showed a higher frozen median with F16
and the same held-out score. Larger instruction-heavy models need their
own cache comparison before choosing which precision to use.

[Exact grades and receipt](2026-12-16-qwen3-q8-six-supplied-f16-native.json)
· [Prior Q8 and Q4 controls](2026-12-13-qwen3-q8-2k-matched-final-native.md)
· [Separate inventory comparison](2026-12-16-qwen3-q8-inventory-f16-kv-native.md)
