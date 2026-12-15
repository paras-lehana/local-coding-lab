# Matched inference seeds and finalist inputs

**16 December 2026.** Verified all **296 ledger parts**, **2,468
attempt seals** and **1,929 configuration IDs**. Only seeds 73 and 74
appear as effective inference settings. The four seed-74 rows are K2
short-literal requests. The current ledger has no recorded third
effective inference seed. Its 21 interval holdout rows with seeded
inputs measure behavior of already generated code.

| Inference seed | Requested | Effective recorded | Outcome recorded as completed |
|---|---:|---:|---:|
| 73 | 2,038 | 1,976 | 1,677 |
| 74 | 4 | 4 | 2 |
| Missing | 426 | 488 | 339 |

An effective setting alone does not establish a complete answer or
a passed rubric. Missing seed fields are still unknown.
[Exact ledger audit](2026-12-16-matched-seed-audit-and-finalist-packets.json)

## K2-Horizon-MoVA

Verified the eight archived publisher-sampler requests, response files,
streams and clean Job receipts. Within each quant and prompt, seed
was the only payload change. Between Q1 and IQ2 at the same seed
and prompt, only the model alias differed. Both used temperature
1.0, top-p 0.95 and the same 192-token output ceiling.

| Artifact and prompt | Seed 73 | Seed 74 |
|---|---|---|
| IQ2_XXS, READY | Exact | Exact |
| IQ2_XXS, Hindi path | Output cap | Exact |
| Q1_0, READY | Output cap | Output cap |
| Q1_0, Hindi path | Output cap | Empty natural stop |

The Hindi difference under IQ2 is an observed sensitivity to
seed on a single literal. Repeat under seed 75 before treating
either result as typical. Four seed-75 packets preserve the other
settings exactly. The original Q1 and IQ2 paths are empty.
At the disk snapshot, Q1 needed **4.91 GiB** more free and IQ2
needed **9.45 GiB** more with the existing reserve, before scratch.
[I?Q2 run](2026-12-11-k2-iq2-matched-sampling-closed.json) ? [Q1 run](2026-12-11-k2-q1-publisher-sampling-closed.json)

## Qwen4-35B-A3B Q4

Prepared three separate cold six-file requests, seeds **73, 74 and
75**, with **temperature 0.2** and the original **512-token
reasoning budget** and **1,024-token reply allowance**. The original
verified replay was greedy. This separate sampling cohort varies the
seed with one fixed nonzero temperature. Other sampling settings,
model placement, KV cache, runtime and source bytes remain part of
the matched conditions and must be verified at generation.

The pinned CPU renderer reproduced **6,614 identical bytes** for all
three packets. All six source returns matched the frozen fixture.
Zero-weight native tokenization with `--no-escape` reproduced the
original **1,765 input IDs**. The default CLI escape processing
returned **1,748 IDs** from those same bytes. Preserve literal
escapes when preparing the token control. Four owned Jobs closed
cleanly on the matching render and tokenizer run.
[Original replay bindings](2026-12-13-qwen4-six-file-native-handoff-preflight.json)
? [Original token calibration](2026-12-13-qwen4-six-file-native-token-calibration.md)

Confirm the generating server uses the frozen token vector, then
run the three packets with separate fresh slots and score exact facts,
citations and elapsed time. A changed-rule save and held-out coding
remain separate trials. No new model answer or quality score was
collected here. Preserve the existing serial Qwen4, LFM3 and compact
Qwen3.5 dispatch order.

## Queue continuity

A standby worker was verified live while the original observer was
still sampling. It waits for that exact Windows process to close.
It starts the next window only after a natural terminal receipt
with zero dispatches and all six original profiles pending. Four
handoff controls accepted a clean expiry and rejected abnormal
closure, prior attempts and a recorded dispatch. The twelve existing
admission controls retained their RAM and commit floors.
