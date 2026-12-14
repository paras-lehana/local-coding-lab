# Qwen3 0.6B Q8 Hindi and Hinglish CPU trial

The eight frozen Hindi and Hinglish requests rendered to **113–212
input tokens** on the Qwen3 0.6B Q8 template and CPU tokenizer. Each
fits the one-slot 2K profile with a 64-token output cap and an additional
128-token margin. The validator reproduced the original 13-token greeting
and verified that thinking is disabled in every render.
[Exact requests, counts and guard receipts](2026-12-14-qwen3-q8-indic-native-token-preflight.json)

| Frozen case | Input tokens |
|---|---:|
| Numerals | 212 |
| Negation | 210 |
| Literal path, identifier and command | 113 |
| Explicit false and zero | 173 |
| Absent facts | 199 |
| Bilingual code fix | 119 |
| Current inline policy precedence | 194 |
| Translation and literal names | 154 |

The bound CPU vocabulary-only Job closed empty after **5.328 s** with
**92.53 MiB** peak commit. The initial render stopped because the offline
renderer requires explicit tool settings. The replay supplied an empty
catalog to the renderer and retained the original native request bodies.
The tokenizer logged that it skipped weight tensors. This stage measured
input sizes and executed zero model requests. The strict language and
coding scores remain open.

The registered native trial uses the same Qwen3 Q8 weight, independently
qualified CPU runtime, prior 2K q8 K/V profile and **1.75 GiB** working-set
ceiling. It keeps the existing **4.25 GiB** available-RAM minimum with
additional commit and ownership guards. It uses a 12-second deadline and
64-token cap per case, so its language results form a separate short-output
cohort. Two of the first window's **147 samples** qualified, with
**4.292 GiB** peak available RAM. The post-ownership reading was
**4.302 GiB**. A new check in the worker deferred before review. Its first
failed condition was not recorded. The Job was never created, zero model
requests were sent, and the waiting HotRod observer resumed. One bounded
retry required another **64 MiB** before spawning the helper and recorded
the RAM, commit, disk and queue checks separately. The model load kept
the same **4.25 GiB** floor.
[Prior CPU greeting](2026-12-04-qwen3-06b-q8-cpu-subset-hi.json)
· [Frozen Indic questions](../benchmarks/fixtures/indic-v1/cases.json)

The retry reached **4.334 GiB** in 107 samples. Two consecutive samples
qualified and the worker passed all four checks on both sides of review.
Available RAM then fell to **4.206 GiB** at the final launch check, about
**45 MiB** below the existing floor. Available commit was **13.94 GiB**.
The launch deferred before the native Job was created. No answers were
generated, and the HotRod observer resumed with the same process identity.

The prior LFM3 Q6 early window ended after 902 samples with **4.844 GiB**
peak available against **5 GiB**, and sent zero requests.

The scoped trim checks watched three exact idle lab observers. The first
peaked at **4.019 GiB** in 90 samples against its near-floor band starting
at **4.20 GiB**. The retry check peaked at **4.248 GiB** in 89 samples
against its band starting at **4.281 GiB**. Both performed zero trims.
No applications were closed or standby cache purged. The normal HotRod,
Bolt and LFM3 queue remains in place.
