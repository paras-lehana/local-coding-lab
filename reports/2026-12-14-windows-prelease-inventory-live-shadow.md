# Live validation of the lighter Windows pre-lease inventory

The in-process Windows scanner agreed with the existing WMI inventory
on the exact process IDs, names and creation times in three live
observations. A disposable Python sleeper carried a known inference
signature and deliberately had no server or loaded weights. Both
inventories detected its two related process entries. The neutral
sleeper and the observation after exit produced zero engine matches.
The existing Ollama daemon reported zero loaded models whenever the
shadow permitted the pre-lease check.

| Live observation | Existing process inventory | In-process scan | Engine matches |
|---|---:|---:|---:|
| Neutral authored process | 1.546 s | 4.79 ms | 0 |
| Authored process with the recognized signature | 1.563 s | 3.87 ms | 2 |
| After both fixtures closed | 1.488 s | 3.54 ms | 0 |

This measures individual inventory calls following the earlier idle
end-to-end comparison. That comparison sampled about **117–121 MiB**
peak working set in the PowerShell helper path. The new shadow calls
process APIs directly. These timings exclude model loading, and no
additional net RAM saving was measured in this experiment.
[Earlier overhead comparison](2026-12-12-windows-admission-inventory-overhead.json)
· [WMI process identity properties](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process)
· [Live identity comparison](2026-12-14-windows-prelease-inventory-live-shadow.json)

The shadow is qualified for a passive pre-lease probe with the tested
Python signature and empty Ollama inventory. The actual trial keeps the
existing guard, available-RAM and commit checks, and exclusive lease.
The live shadow ran below the next inference admission. Both timed
fixtures and their launchers exited normally. A native executable match and access-denied
process identity still merit a separate live proof before changing the
authoritative admission path.
