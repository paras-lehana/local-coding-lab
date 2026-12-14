# LFM3 inventory and worker-pool drafts

Two archived LFM3 1.7B Q4_K_M requests used the frozen coding prompts,
one 8K CPU slot, f16 KV, thinking off, and a 3,072-token reply ceiling.
The inventory request ended at the ceiling after **179.828 s**. The
worker-pool request did so after **194.344 s**. The original receipts,
request bytes, stream reconstructions and shared native Job closure
were verified.

| Exact visible draft | Fence closed | Frozen checks | Carried-stock checks | Reset-stock checks |
|---|---:|---:|---:|---:|
| Inventory, first reserve | 5.547 s | 2/10 | 3/18 | 11/18 |
| Inventory, sixth fence | 158.781 s | 10/10 | 18/18 | 18/18 |
| Worker pool, first fence | 54.141 s | 5/10 QuickJS assertions | — | — |

The sixth inventory block left stock and requests intact across all
eight rejected stages in each transaction mode. It also returned the
exact results for duplicate quantities, multi-SKU rollbacks and large
integer balances. The first inventory implementation and the authored
mutate-first control each passed only three carried-stock stages.
Four other inventory fences were screened. Two contained Python syntax
errors and two had no top-level `reserve` definition.

The worker-pool block checked the five invalid limits. For a valid
limit it returned undefined without invoking the callback. Empty
input, ordered bounded execution, synchronous results, error
propagation and stopping new work after failure all failed. The ten
other visible blocks lacked an independent `mapLimit` definition.
A later Windows Node replay scored the same fence **6/11**. The
process saw no unhandled rejections, and the callback still never
ran. [Exact Node checks](2026-12-14-lfm3-worker-pool-draft-windows-node.md)

The authored reference passed all inventory checks and all ten
worker-pool assertions. The two inventory runs used bounded WASI
guests. Worker assertions reused the original checks independently in
fresh QuickJS guests with virtual timers. Native inference requests
during this replay totaled zero.

The inventory result earns a native retry with a concise source-only
instruction, tested separately from a larger reply cap. Require one
normal-stop answer, then rerun both the frozen suite and the transaction
checks. The worker-pool retry needs actual callback execution,
concurrency and failure handling. Keep the twenty-minute comparison
window and the separately tracked native delivery outcomes.

[Exact replay and controls](2026-12-14-lfm3-inventory-and-worker-pool-drafts.json) ·
[Ledger adoption](2026-12-14-lfm3-inventory-and-worker-pool-adoption.json) ·
[Original CPU8K responses](2026-12-10-lfm3-q4-cpu8k-frozen-full12-and-thinking.json)
