# Strata 0.2.33 changes the Qwen4 comparison

Release feed 158 verified with the same Ed25519 key as feed 157.
An altered feed failed verification. The Windows Control and CUDA 13
Qwen4 package digests agree across the signed feed, release checksums
and GitHub asset metadata. The engine lists SM86 and driver 580.65
or later. The available 3080 driver was 621.47 when checked.
[Publisher release](https://github.com/Niko1221/Strata/releases/tag/v0.2.33) ·
[Signed evidence and exact artifacts](2026-12-17-strata-233-qwen4-release-pins.json)

The release fixes a drafting selection bug in 0.2.32. Selecting
DFlash2 for a packaged Qwen4 tier could run MTP because the drafter
was looked up in the wrong directory. Verify the active backend in
the server log before timing it. The release also makes a calibrated
expert order the default for NVIDIA Qwen4 GGUF installs. Upstream
measured 4–30% higher decode on a 12 GB 3060 and a change in top word
at about 1.5% of evaluated positions. Its separate RTX 30 exact
kernel change applies to cards with at least 20 GB. The notes
explicitly list the 10 GB 3080 outside that change.
[Publisher measurements and caveats](https://github.com/Niko1221/Strata/releases/tag/v0.2.33#whats-new)

1. Run the baseline with drafting off, one slot and a fresh flat
   expert profile. Set `STRATA_QWEN4_STRP_PROFILE=0` before setup for
   that isolated profile. Record the actual expert profile hash.
2. Compare the calibrated order on the same engine build, model,
   template, output budget and prompt variants. Evaluate correct
   saved edits and citations alongside cold prefill and decode.
3. Pin the drafter and confirm that the logs name DFlash2. Compare
   draft-off, MTP and DFlash2 on the same expert-order profile.
   Preserve cold, exact repeat and changed-source observations.

Control and the engine together require about 1.495 GiB for retained
archives plus expanded files. Reusing the prior storage estimate
gives 38.871 GiB for Compact v2 and 42.385 GiB for Compact v3,
including the 12.5 GiB reserve. Those estimates require confirming
the same model payload and conversion path. This step downloaded
release metadata and made zero native requests.
[Prior measured storage inputs](2026-12-16-strata-232-windows-route-and-storage.md#storage-on-e)
