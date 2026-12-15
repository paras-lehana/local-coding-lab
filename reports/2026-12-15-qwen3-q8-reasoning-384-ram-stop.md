# Qwen3 Q8 reasoning · Windows RAM stop

Qwen3 0.6B Q8 loaded under the original CPU profile and accepted the
**384-token reasoning** request. It finished prefill with **337 input
tokens** and its last progress line reported **196 generated tokens**.
Windows free RAM crossed the 2.50 GiB stop floor before the server
returned an answer. The unrestricted arm sent no generation request.
[Exact native evidence](2026-12-15-qwen3-q8-reasoning-384-ram-stop.json)

| Metric | Observed |
|---|---:|
| Time to ready | 5.953 s |
| Available physical RAM at admission | 4.540 GiB |
| Lowest sampled available physical RAM | 2.406 GiB |
| Peak Qwen working set | 0.779 GiB |
| Peak Qwen private memory | 0.227 GiB |
| Job lifetime including cleanup | 36.359 s |

The last three samples have the same **0.779 GiB** Qwen working set and
**0.227 GiB** private memory while available physical RAM falls from
2.957 GiB to 2.406 GiB. The sampler logged the 384-token budget for the
actual request. The incomplete turn has no coding grade. The Job exited
with an empty process tree, and the before/after Windows hardware-event
inventories match.

The 1 GiB working-set comparison remains useful for admission since both
observed Q8 runs stayed below its cap. This stop shows the limit of that
change. A smaller cap may leave the model's footprint unchanged and
cannot guarantee the host reserve during a pressure spike.
[Separate 1 GiB comparison](2026-12-15-qwen3-q8-resident1-admission.md)

The old Bonsai watcher treated the retained Qwen native receipt directory
as an active process. With Qwen's clean Job closure verified, I started a
fresh stock-then-patched Bonsai dry window under the same 2.50 GiB
physical RAM, 8 GiB available commit and 896 MiB Job limits. The old
watchers retain their original records. [Bonsai candidate build](2026-12-15-bonsai-prism-compact-scheduler-built.md)
