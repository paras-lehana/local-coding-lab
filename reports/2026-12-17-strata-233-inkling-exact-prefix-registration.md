# Strata Inkling GPU qualification with the exact SQL prefix

The original 4K CPU SQL runs recorded the same render SHA-256 and
the same **137-token** count. I reconstructed the 740-byte rendered
input from their frozen messages and minimal-effort template, then
verified both recorded hashes. The pinned b13016 CPU tokenizer
reproduced the 137 IDs from a zero-tensor copy of the model's
metadata. Decoding those IDs restored the exact prompt bytes,
including the Inkling control tokens. These IDs are a reproducible
reconstruction of the prompt, with the native render receipts as
the byte-level reference.
[Exact input, tokenizer and decoder receipts](2026-12-17-strata-233-inkling-exact-prefix-registration.json) ·
[CPU SQL baseline](2026-12-17-inkling32-compact-4k-frozen-sql-cap512.md)

The queued Strata test uses the already staged **0.1.83 CUDA 13**
binary on the RTX 3080, with the exact Compact32 weights and those
137 IDs. The launch uses a single 4K slot, FP16 attention cache,
greedy sampling and drafting off. It sets **1.25 GiB** for VRAM
experts, **0.50 GiB** for RAM experts and enables SSD expert
backing. The request permits **four generated tokens** within a
240-second owned Job. This qualifies the backend on real input.
A completed SQL response needs its own run because the direct CLI
has no matching 128/512 reasoning cap in this mode.
[Staged model-open evidence](2026-12-17-strata-233-inkling-compact32-metadata.md) ·
[Pinned direct token path](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_main.cpp#L1462)

The successor waits for the extended Bonsai Job's verified closure
and report. Qwen4's 16K changed-rule case keeps first priority when
its admission passes. Otherwise the Strata probe requires **8 GiB
available physical RAM**, **11 GiB available commit**, and
**6,144 MiB free VRAM**. It rechecks the exact model and component
files and the reviewed Windows event history before occupying the
slot. The stop floors retain 3 GiB RAM, 6 GiB commit and 1,800 MiB
VRAM. A new stopping event ends the attempt. The registration
itself generated zero model tokens.
