# Inkling 2 Mini 32K compact GGUF · first native replies

The 6.82 GiB compact pack returned the exact English greeting and Hindi
file path in a 2K CPU slot. The earlier 7.90 GiB UD-IQ2_XXS pack returned
the same literals. Both used F16 CPU K/V, native minimal effort, one slot,
a 1.5 GiB working-set cap and the same request sampler.

| Exact reply | Previous UD-IQ2_XXS wall time | 32K compact wall time | Compact first visible |
|---|---:|---:|---:|
| `READY` | 33.05 s | 19.42 s | 18.55 s |
| `logs/आज.txt` | 112.56 s | 63.80 s | 60.65 s |

The only command changes were the weight path and model alias. The three
logical passes were retained. Windows showed **7.09 GiB RAM and 10.04 GiB
commit available** at startup. The run allocated **264 MiB F16 CPU K/V**
and **3.66 MiB recurrent state**. The minimum available host RAM was
**5.25 GiB**. Host load varied between the archived and current Jobs.

This establishes basic delivery for the smaller pack on the 3080
workstation's CPU profile. The 32K pack was tested at a 2K slot. Its
coding, file retrieval, higher occupied context and saved editor changes
still need tests. Repeat the earlier 4K capped SQL task with the same
2,048-token output allowance and the reviewed 12 GiB commit floor when
the higher-priority work admits.

[Exact native replies and memory](2026-12-16-inkling32-cpu2k-native-literals.json)
· [Previous portable pack](2026-12-10-inkling-cpu2k-low-post-watchdog-native.json)
· [Earlier SQL outcome](2026-12-11-inkling-mini-sql-cap128-780s-reviewed.json)
