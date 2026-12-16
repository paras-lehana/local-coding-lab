# Bonsai extended CPU coding registration

Bonsai's bound one-proposal CPU case returned the first 512 tokens
and reached the output cap. The previous GPU reply on the same frozen
TTL/LRU problem used 876 output tokens in a different configuration.
The new CPU diagnostic preserves the original 4K one-proposal launch
and frozen prompt, raises the output allowance to **1,536 tokens**,
and raises the whole-request deadline to **3,600 seconds**. Its owned
server Job has a separate **5,000-second** envelope. Treat the output
and deadline changes together as a completion diagnostic.
[Bounded CPU result](2026-12-17-bonsai-one-proposal-frozen-ttl-lru.md) ·
[Earlier GPU result](2026-12-07-bonsai-2p5-ptq1-gpu30-ttl_lru512.json)

The helper retains the 2.75 GiB engine working-set cap, the same
load and stop floors, and one owned native process. Two smoke jobs
verified natural exit and a pre-resume observer stop. Both closed
cleanly. The exact long envelope passed request validation. The
matched plain run must close and publish its evidence before the
new observer tries Qwen4 first and then this Bonsai case.

Grade generated code only after a complete terminal answer, source
review, and isolated execution. The 1,200-second ranking remains a
separate cohort. The registration sent zero native model requests.
[Exact registration and smoke receipts](2026-12-17-bonsai-extended-coding-registration.json)
