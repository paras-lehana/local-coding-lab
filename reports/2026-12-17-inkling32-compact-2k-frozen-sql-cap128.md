# Compact Inkling Mini with 2K context and a 128-token reasoning cap

The 2K CPU slot returned the **same SQL bytes** as the 4K Compact32
slot, finished in **121.97 seconds**, and independently passed **0/20**
checks. The SQLite guest reproduced 0/20 for the portable pack, 20/20
for the positive control and 0/20 for the negative control.

| Compact32 slot | Actual cold input | First visible | Total time | Output | CPU F16 K/V | SQLite |
|---|---:|---:|---:|---:|---:|---:|
| 4K | 137 | 80.31 s | 125.02 s | 238 | 328 MiB | 0/20 |
| 2K | 137 | 77.47 s | 121.97 s | 238 | 264 MiB | 0/20 |

Both cases used the same mixed pack, rendered input, native minimal
effort and activated 128-token reasoning budget. Both exhausted that
budget and closed with `stop`. The 2K arm also reduced the total output
allowance from 2,048 to 1,024. Both replies used 238 output tokens, so
neither reached the total output cap. The 3.05-second difference is
one measurement per slot. The recurrent state remained at **3.66 MiB**.

The 2K run sampled a maximum of 1.500 GiB engine working set and
0.936 GiB private memory, with minima of 6.404 GiB available physical
RAM and 10.866 GiB available Windows commit. The owned process exited
cleanly and tracked events stayed unchanged.

The intended 4K **512-token** condition had 8.141 GiB available RAM
and 11.991 GiB available commit at the final check, below its 12 GiB
commit floor. It sent zero model requests and has no correctness
score. The serial queue now rechecks that exact condition after
Qwen4 16K. The matched larger-budget comparison remains open.

[Native closeout and SQLite grade](2026-12-17-inkling32-compact-2k-frozen-sql-cap128-native.json) ·
[Original 4K comparison](2026-12-17-inkling32-compact-frozen-sql.md) ·
[Ledger seal](2026-12-17-inkling32-compact-2k-frozen-sql-cap128-adoption.json)
