# LFM3 Q6_K reads six files and hits the final output cap

LFM3 1.7B Q6_K read all **six required files** from the synthetic repo in order,
starting with `AGENTS.md`. The final turn consumed **1,024 output tokens** and
returned zero visible text in a **207.67 s** workflow. The final-answer grade
remains unset.

| Native setting or measurement | Observed |
|---|---:|
| Slot and KV | One 8,192-token CPU slot, F16 K and V |
| Required reads whose exact content reached a subsequent turn | 6/6 |
| Native responses | 7 |
| First and final input | 524 and 2,117 tokens |
| Reserved CPU KV | 101 MiB across two buffers |
| Peak working set and private memory | 1.500 GiB and 0.254 GiB |
| Minimum available physical RAM and Windows commit | 3.554 GiB and 4.733 GiB |

The earlier Q4_K_M run used the same opening request and also read all six
files before spending its entire final allowance on reasoning. It took
131.58 s in a different memory window. This pair establishes the same
completion failure at both precisions. It leaves the size of any speed effect
from precision unresolved. Windows event inventories matched before and after
the CPU run, the owned process exited, and the weighted queue resumed.

For the next LFM3 comparison, hold the exact sources and final output allowance
fixed while verifying a reasoning-only limit on the final turn. Then test a
larger final allowance separately. Track complete grounded answers as well as
tool success. The original weighted LFM3 profile retains its own admission.

[Q6 native evidence](2026-12-16-lfm3-q6-bounded-real-files-native.json)
· [Q4 comparison](2026-12-10-lfm3-q4-eager-deferred-real-grounding.json)
· [Experiment tables](2026-12-16-experiment-tables-lfm3-q6-bounded-real-files-v1/index.md)
· [Ledger adoption](2026-12-16-lfm3-q6-bounded-real-files-adoption.json)
