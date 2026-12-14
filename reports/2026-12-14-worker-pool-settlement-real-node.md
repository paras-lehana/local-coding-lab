# Worker-pool settlement with real Windows Node timers

The four exact archived implementations reproduced all **12** separate
QuickJS barrier and rejection verdicts in **Node v24.14.0**. Node used
real timers and recorded the process unhandled-rejection hook. This
replay used saved responses and made zero new model requests.

| Archived deployment | Reject while a peer is pending | Wait for replacement and preserve order | Preserve null rejection | Passed | Unhandled rejection observed |
|---|---|---|---|---:|---|
| Recursive Flint UD-IQ3_XXS | Pass | Pass | Pass | **3/3** | No |
| Qwen4 35B Q4, CPU q8 KV, reasoning cap 512 | Fail | Fail | Pass | **1/3** | No |
| Qwen2.5-Coder 14B Q4 | Fail | Fail | Fail | **0/3** | No |
| Qwen3 8B Q4 GPU37 | Fail | Fail | Fail | **0/3** | No |

The Qwen4 answer awaits running workers in its error path and never
resolves its separate promise on success. This accounts for the failed
first-error and refill checks. The
Coder 14B answer also settles before its replacement worker completes
and loses a null rejection. The 8B answer fails to start the expected
workers. These observations explain which finite scheduling behaviors
a simple pass count can hide. The original frozen coding totals retain
their separately reviewed results.
[Virtual-time baseline](2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)

## Validity and scope

The exact fixture used its **250 ms** barrier deadline. Before the
four candidate replies, four authored positive and negative controls
matched all **12** reference assertions and exact failure reasons. A
separate authored rejection confirmed that real Node process monitoring
was active. The Windows entrypoint changed only the isolated input
paths and platform check. The runner used a zero-capability AppContainer,
a bounded one-process Job, a 64 MiB old-space limit and the existing
3.35 GiB host admission. The AppContainer rejected protected-file
read/write and could not connect to the positively checked local listener.
[Windows sandbox qualification](2026-12-14-worker-pool-native-windows-preflight.md)
· [Cases, source pins and resource receipts](2026-12-14-worker-pool-settlement-real-node.json)
