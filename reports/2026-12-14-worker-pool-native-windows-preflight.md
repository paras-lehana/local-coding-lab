# Windows worker-pool grader preflight and native queue

## Current admission

The Qwen4 zero-checkpoint, 12,267-token control recorded **275 samples**
through 06:59 IST. Available RAM ranged from **2.47 to 4.16 GiB** with
**zero eligible samples** against the **10 GiB** floor. The last sample
showed **3.07 GiB RAM**, **13.07 GiB commit headroom** and **5,744 MiB
free VRAM**. The early **5 GiB** LFM3 Q6 lane and regular **5.25 GiB**
LFM3 comparisons were still waiting. The verified Qwen4 lookup-table
inference comparison remains a successor. [Cache arm and exact predecessor](2026-12-14-qwen4-cache-first-arm-deferred-and-control-sampling.json)
· [Fixed-table native successor](2026-12-14-qwen4-ple-alias-native-successor.json)

Around **07:24 IST**, the Qwen4 control had **376 samples** and still
zero admissions. The early LFM3 observer closed after **1,190**
observations with a **4.16 GiB** peak and zero native requests. The regular
LFM3 owner and four registered successors were verified live. The short
early lane needed **5 GiB** and enough runway to return the inference slot
to Qwen4.

Windows separately reported **3,123 MiB available**, including roughly
**2,991 MiB on standby**. The earlier loopback Ollama check showed zero
loaded models. Only the exact childless lab observers were considered
for working-set trimming. The renewed 45-sample check peaked at
**3.23 GiB**, below the **3.30 GiB** intervention band, so it made no
trim. The completed proof attempts retained their captured receipts.
Six closed, hash-verified staging copies totalled **548,281,344 bytes**.
After cleanup E: showed **13.00 GiB** available. Windows listed no residual
package folder with the test profile prefix. [Windows memory counters](https://learn.microsoft.com/en-us/windows/win32/memory/memory-performance-information)

## Restore the two archived Node grading cases

The Qwen3 8B Q4 and Qwen3.5 0.8B Q8 replies still need Node's real
process-level unhandled-rejection check. The earlier QuickJS guest
preserves the **2/10** independent result for the 8B and **3/9 scored**
for the 0.8B. Its Infinity case and both original Node totals remain
unscored. [Exact QuickJS outcomes](2026-12-14-worker-pool-quiescence-and-interrupt.md)

The staged Windows route uses **Node v24.14.0**, signed by OpenJS
Foundation, SHA-256
`63c259c81e5d472b5f11c8d506070130cb04a1ecf84b80377a34ed6ec9048088`.
The launcher compiled locally. Before model code runs, the authored
probe must verify an AppContainer with zero capabilities, denial of
access to a separate disposable file, and denial of a connection to
a functioning loopback listener. The launcher holds Node suspended
until it verifies the token and one-process Job. The Job limits the
child's CPU time and commit, and the wrapper enforces wall time and
a **3 GiB** running RAM stop. Each new child also requires a fresh
**3.35 GiB** archive admission on the verified prelaunch head.
[Microsoft AppContainer launch](https://learn.microsoft.com/en-us/windows/win32/secauthz/implementing-an-appcontainer)
· [Windows Job objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)

The first observer expired before staging. The next reached **3.37 GiB**
and tried the authored probe with a derived, unregistered AppContainer
identity. Windows returned error **2** during process creation, with
zero child output. The revised launcher successfully compiled with the
documented temporary profile setup and exact-profile cleanup. The next
attempt staged the signed executable and missed its separate launch window.
A fourth attempt ended before staging at **3.04 GiB** available.
The thin follow-up observer used **17.64 MiB** resident while waiting
and verified the exact Qwen4 owner. It reached **3.37 GiB** and launched
the registered-profile probe. Windows returned error **203** before
a child started. The first environment block carried only `SystemDrive`
and `SystemRoot`. The next build uses Windows' reported AppContainer
folder for `LOCALAPPDATA`, `TEMP` and `TMP` in the minimal block. It
compiled successfully and started Node with the verified package token.
Node then received `EPERM` walking to the drive root during entry-file
resolution. The next launcher preserves the already resolved main script
path and waits for the Job account to reach zero after exit. The launcher grants access only to the disposable scope files.
[Microsoft profile-folder API](https://learn.microsoft.com/en-us/windows/win32/api/userenv/nf-userenv-getappcontainerfolderpath)

The registered-profile launcher SHA-256 was
`c12aaee7e8b69354fe68ba447609951a619f42345a568145f9fe0e5bc5befc5d`.
The launcher with the explicit environment is
`8e909207b057e81f0dd669b0641e190eba27fda94a4c524333ac75ed859887a0`.
Its private waiting receipt SHA-256 is
`0bf1b01569f7c29cd78773f57bd1b1dfd862c10dfa7ae78cb9a8cb7e99a698b7`.

## Author controls and first archive results

The corrected Node process returned **EPERM** for reads and writes against
the protected marker. Its loopback connection got **ETIMEDOUT**. The parent
connected to the same listener immediately before and afterwards and observed
no child connection. The host verified the exact AppContainer token, zero
capabilities, an empty Job on exit and temporary-profile removal. This probe
used **30.77 MiB** peak resident memory. The launcher SHA-256 is
`61f878042f2710e60498c5a18791fc367668ceddb5f80e855fee9d05eb8cf7d9`.
[Node entry-path option](https://nodejs.org/download/release/v24.14.0/docs/api/cli.html#--preserve-symlinks-main)

The exact frozen evaluator returned **11/11** for the authored solution.
The separate authored rejection failed the real `unhandledRejection` hook
while passing the first-failure behavior assertion. The 8B archive's full
suite exited without a verdict. The compact archive reproduced the V8 heap
limit. The full frozen totals stay unset. Both deployments ran all ten named
cases independently, and both failed to preserve the first rejection.
Neither process reported an unhandled rejection in that scenario.

| Archived deployment | Complete original suite | Independent assertions | No-verdict cases |
|---|---|---|---|
| Qwen3 8B Q4 GPU37 | Clean exit without a verdict | **2/8 scored** | Empty input and NaN |
| Qwen3.5 0.8B Q8 CPU | V8 heap limit, exit 134 | **3/9 scored** | Infinity hit V8's heap limit |

The 8B signature omits the callback parameter, and its work queue never
calls the outer promise's resolve function. Empty input and a NaN limit
start no work and leave the returned promise pending. This matches the
earlier QuickJS quiescence checks.

The compact reply accepts Infinity in its validation. Its inner loop
keeps the item index fixed and keeps allocating an item and a closure.
On finite limits it queues callbacks without executing them. The exact
Infinity case reproduced the heap limit in isolation. Report the
source defect and keep the resource-limited assertion unscored.
[Exact Windows diagnostic results](2026-12-14-worker-pool-native-windows-results.json)
· [Canonical matrix adoption](2026-12-14-worker-pool-native-windows-adoption.json)
