# Bonsai 3.5 GiB residency starts after the editor admission window

**04:56 IST.** The runs still matched at **199 tokens**. The 3.5 GiB
ceiling reached the boundary in **573.19 s**, versus **683.52 s**.
The next 8K Qwen4 Continue attempt has verified all four original
working-set profiles. It waits for a successful closed Bonsai grade
and two real resource samples meeting an existing Qwen4 launch profile
before opening a new admission window. The dedicated workbench has
yet to open. The 16K two-save case remains a separate test.

**04:53 IST.** The 3.5 GiB replay reached **128 tokens in 406.75 s**,
against **480.41 s** at 2.75 GiB. The full visible prefix still
matched. A verifier is waiting for the native Job to close. It runs the
frozen guest checks if the complete answer matches the previously
reviewed source and the original resource checks pass.

The 3.5 GiB CPU Bonsai run reached 32 tokens in **183.30 seconds**.
The same 2.75 GiB plain run took **202.89 seconds** and returned the
same visible bytes. The replay uses the same 164-token prompt,
1,536-token output allowance, 3,600-second deadline and F16 CPU cache.
The request is still generating and the new profile has no final
behavior grade.

| Measurement | 2.75 GiB plain baseline | 3.5 GiB plain at 04:49 IST |
|---|---:|---:|
| First visible token | 115.23 s | 112.28 s |
| 32 visible tokens | 202.89 s | 183.30 s |
| Visible text through the 32-token boundary | Same bytes | Same bytes |
| Peak process working set | 2.750 GiB | 3.500 GiB |
| Peak process private memory | 0.571 GiB | 0.571 GiB |
| CPU attention KV buffer | 256 MiB | 256 MiB |
| Minimum Windows available RAM | 4.150 GiB | 3.823 GiB so far |
| Minimum Windows available commit | 10.336 GiB | 10.643 GiB so far |

The baseline resource bounds cover the full Job. The live bounds cover
169 samples through token 35. The follow-up started with 7.671 GiB
available RAM and 11.368 GiB available commit. The working-set cap
controls resident pages. The model process and total Windows commit
have separate counters. The after-run collector waits for the exact
Job and event receipts before recording full-answer equality.
[Original baseline and grade](2026-12-17-bonsai-plain-extended-frozen-ttl-lru.md) ·
[Residency comparison design](2026-12-17-bonsai-plain-residency-and-page-faults.md)

## Completed admission windows

| Ordered scope | Samples | Peak available commit | Outcome |
|---|---:|---:|---|
| Strata SM86 expert-allocation telemetry build | 105 | 11.678 GiB | Below 12 GiB. No compiler or GPU request. |
| Qwen4 8K Continue changed-rule reread | 35 | 11.747 GiB | Below 12 GiB. No workbench or native request. |
| Bonsai 3.5 GiB review gate | 3 | 11.430 GiB | Qualified against 6.2 GiB physical RAM and 9.5 GiB commit. |

The first Bonsai dispatcher passed review then failed before launch
because its second profile setup reapplied changes to a cached Python
module. A fresh attempt using the base interpreter also stopped before
launch because the verified editor handoff imports Playwright. The
successful attempt uses the existing lab environment and verifies the
already-bound command, prompt, deadlines, limits and file hashes in
place. Both failures and all memory floors are preserved. No owner
application was closed. The Qwen4 two-save 16K workflow and the Strata
allocation measurement remain open.
[Qwen4 context budget](2026-12-17-qwen4-reread-and-two-save-budget.md) ·
[Current plan and rankings](../docs/tasks/2026-12-11-december-article-review/2026-12-16-decision-and-ranking.md)

| Receipt | SHA-256 |
|---|---|
| Strata build disposition | `dc8301448dfa53f4d24622e3f49ae2bd865dc7dc216d93e1daea97a077849d12` |
| Strata GPU disposition | `d40feef4311ed87a2c311493a0b3cff5c8dcdea8632f39d6aee41ca762bc6f39` |
| Qwen4 editor admission disposition | `7f4fce04cfda6bd70ac7310b1d2427dbe4e6165aca7dc036d4b457d8d72bb925` |
| Bonsai residency plan | `9b62c194b97caa55786481ac380dcb5cad94d2121b454c83af5b829d870bc25d` |
| Bonsai verified request | `98cc8df69a970516a5c85d240c25279c98cd1669bbcb3c14988aaa57c4abdb5b` |
| Shared plain prompt render | `617d7474e5a8172767567588ee8b135619a714609e2cb8db118a459722249124` |
| Conditioned next Qwen4 editor plan | `a6cc396cbe7099f153b56551e04151c3ab8f1b51a650419dc721863e156fd768` |
