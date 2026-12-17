# Compact32 Inkling's 32-token reasoning replay stopped on host RAM

The replay used the exact same 574 rendered input tokens, four source bodies,
3K CPU F16 slot, 1.50 GiB working-set ceiling and 2,048-token output limit as
the 128-token reference. The only server argument change was the reasoning
cap. Both runs exhausted their configured reasoning budgets.

| Measurement | 128 reasoning tokens | 32 reasoning tokens |
|---|---:|---:|
| First visible text | 142.31 s | 101.23 s |
| Lowest sampled available RAM | 6.250 GiB | 2.936 GiB |
| Lowest sampled available commit | 10.044 GiB | 5.596 GiB |
| Final result | Raw Python, 6/6 | RAM stop, 1,406 partial characters |

The 32-token stream began visible output 41.08 seconds earlier in this pair.
The host memory guard then closed the owned Job before a normal reply
terminal. Behavioral quality stays ungraded for this attempt. The 128-token
score still applies to the completed reference. Repeat the 32-token case
when it can reach a terminal reply without changing the resource guard.

## Safe memory check before the next model

After the Job exited, the Ollama desktop app had a 4.38 GiB working set and
its server listed zero loaded models. A single Windows `K32EmptyWorkingSet`
call removed nearly all the app's resident pages while the desktop process
and server stayed open. Immediately available RAM moved from **3.66 to 4.08
GiB**, and available commit stayed near **6.94 GiB**. The app's private
commit was unchanged at that immediate sample. About three minutes later,
available RAM and commit were **8.05 and 11.35 GiB**, and the same app's
private allocation had fallen to about **63 MiB**. That later snapshot
includes other changes in application and Windows memory state. No app was
closed and no model was unloaded. Recheck fresh admission before reuse.
[Windows working sets](https://learn.microsoft.com/en-us/windows/win32/memory/working-set) ·
[Windows trim API](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-emptyworkingset) ·
[Ollama model inventory](https://docs.ollama.com/api/ps)

[Native run](2026-12-17-inkling32-four-attachment-cap32-native.json) ·
[Completed reference](2026-12-17-inkling32-four-attachment-implementation.md) ·
[Memory samples](2026-12-17-idle-ollama-working-set-trim.json) ·
[Ledger adoption](2026-12-17-inkling32-four-attachment-cap32-adoption.json)
