# Windows benchmark preflight uses one WMI scan

The shared benchmark controller now queries the full Windows process
inventory once. It previously called the narrower launcher inventory
immediately before the broader query. The broader WMI query includes
all three of the narrow query's native names and also recognizes
other runtime processes. It still records the inventory, checks
Ollama's loaded models, and checks whether the trial can bind its port.
The native launcher independently checks for an existing server before
starting its child. The existing memory, event and ownership checks
still govern weighted runs.

| Windows preflight | WMI calls | Paired runs | Median wall time |
|---|---:|---:|---:|
| Previous | 2 | 3 | 3.361 s |
| Current | 1 | 3 | 1.847 s |

The six observations alternated the order across pairs while the local
Ollama daemon reported zero loaded models. The actual preflight blocked
when an ephemeral loopback port was held by an owned socket. Unit checks
cover a failed WMI call, engine presence, and a loaded or unqueryable
Ollama daemon. The previous native-name probes also verified that the
broad WMI query detects the launcher name `strata-q36.exe` and the
additional `llama-bench.exe`. The narrower launcher check remains
independent.

The median fell by 1.514 seconds, about 45%. The change avoids one
short-lived PowerShell helper per preflight. The earlier helper
measurement reached 117–121 MiB peak working set. That figure measures
individual helper peaks. It gives no estimate of resident RAM recovered
by this change because the old helpers ran sequentially.

The serial observer's 248th sample measured 2.906 GiB available RAM,
5.840 GiB available commit, and 12.996 GiB free on E:. No profile had
qualified at that sample. No lab model was resident during the
comparison. The probe made zero model requests, so the attempt ledger
and model rankings retain their previous values.

[Raw live comparison](2026-12-16-single-wmi-prelease.json) ·
[Earlier helper footprint](2026-12-12-windows-admission-inventory-overhead.json) ·
[Native-name validation](2026-12-14-windows-prelease-inventory-live-shadow.md) ·
[Current queue](../docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)
