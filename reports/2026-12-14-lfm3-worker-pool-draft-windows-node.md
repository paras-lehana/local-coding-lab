# LFM3 Q4 worker-pool draft in Windows Node

The unchanged first `mapLimit` fence from LFM3's output-limited reply
passed **6/11** frozen assertions in Node v24.14.0. It rejected all
five invalid limits and produced no process-level unhandled
rejections. For valid limits it returned `undefined` without
starting any callback. The no-rejection pass therefore provides no
evidence about handling rejection during real work.

| Case | Result |
| --- | --- |
| Authored valid worker pool | 11/11 |
| Authored unhandled-rejection control | The process hook caught the injected error |
| Exact LFM3 fence | Five limit checks and the process assertion passed. Empty input, ordered bounded concurrency, synchronous values, thrown error propagation and halting new work failed. |

The zero-capability AppContainer denied reads and writes outside the
test directory and reached no loopback listener. The same listener
was reachable from the parent immediately before and after. Every
grader Job closed empty and removed its profile. The draft replay's
peak working set was **32.15 MiB**. The runner released the staged
Node binary after the run.

The earlier QuickJS replay remains **5/10**. Both are grades of a
visible draft. The native model response still ended at its
3,072-token output cap without a complete final answer. Keep the
source-only and larger-budget retries open.

[Node verdicts, isolation and receipt hashes](2026-12-14-lfm3-worker-pool-draft-windows-node.json) ·
[Original draft and output limit](2026-12-14-lfm3-inventory-and-worker-pool-drafts.md) ·
[Native rerun registration](2026-12-14-lfm3-inventory-worker-native-registration.md)
