# Flash-Next loop adapter on Windows

The official Strata Windows release already contains the Flash-Next loop
implementation in **`strata.exe`**. The same archive's
**`strata-q4-lite.exe`** lacks all six loop-related strings searched in
the compiled images. The upstream merge landed on 4 December, and the
current signed Windows feed still points to the verified 0.1.79 CUDA 13
package. Use the main executable for the first test and keep the old
fork as a historical comparison. [Upstream merge](https://github.com/Niko1221/Strata/commit/613f42346e0d74ad0f18af6c6106bcdbf40e20db)
· [Signed release](https://github.com/Niko1221/Strata/releases/tag/v0.2.31)
· [Exact receipt](2026-12-15-flash-loop-windows-release.json)

| Check | Measured result |
|---|---|
| Merged adapter | Read all **280,990,760 bytes** and matched the publisher SHA-256. All **70,222,976** F32 values across **863** tensors were finite. |
| Windows release | Read all **756,392,366** compressed bytes, matched the signed feed and manifest, and hashed both complete x64 executables. The feed lists SM86. |
| Disk | NTFS compression reclaimed **61.7 MiB** from two closed Tandem scratch files and two inactive Strata DLLs. All four retained their hashes and file identities. |

The adapter's 4 × 2,560 workspace matches the official 48-layer base,
which has **512** routed experts per layer. The loop repeats physical
layers 16–31. A two-pass run visits **64** layers per token, sharing
the original weights and adding **12** recurrent state slots and **4**
sparse-attention slots. Budget the extra adapter and state in the GPU
admission calculation. The runtime documentation describes a lazy T=1
graph bank that used another **66 MiB** on the publisher's RTX 3090.
[Release source](https://github.com/Niko1221/Strata/blob/68d642db54d4e41054f74ff09d9d173dbcaa446d/docs/LOOPED_ADAPTER.md)
· [Verified adapter card](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next/tree/c707de020992f96d20171addb696cf5a1b5938a2)

## Matched coding and context comparison

| Arm | Test |
|---|---|
| Stock | No overlay, drafting off, fixed base artifact and lookup table. Capture an exact greeting, frozen code and the two-phase file edit. |
| Loaded bypass | Load the overlay at two passes, send explicit `loop_passes: 1`, and compare greedy tokens with stock. Record the first bypass request and a repeat to measure the lazy graph. |
| Two passes | Send `loop_passes: 2` in an independent conversation at the same effort, seed and deadline. Set `loop_cd_omega: 0`. Score full code, correct saves and changed-rule recall. |
| Cross-mode cache control | Reuse the exact prompt first within an arm, then alternate 1 → 2 → 1. Record processed and reused prefix tokens at each turn and verify the answer reads the updated file. |

The runtime's per-request `loop_passes: 1` bypasses all adapter math.
With two passes loaded, the valid depth controls are 1 and 2. Changing
the depth also changes the conversation cache key. Start with one slot,
INT8 KV, drafting off, and explicit request controls. Stock and bypass
answers establish the control before attributing any difference to deeper
reasoning. Increase occupied context and test DFlash2 after the matched
coding run. [Current loop controls](https://github.com/Niko1221/Strata/blob/68d642db54d4e41054f74ff09d9d173dbcaa446d/docs/LOOPED_ADAPTER.md#L15-L30)

The signed Windows frontend has since delivered the archived long prompt
byte-identically to a mock engine at depths 1, 2 and 1. Its nine upstream
tests passed. Native cache reuse and model output remain open.
[Exact loopback replay](2026-12-15-flash-loop-frontend-replay.md)

The former Q2 GGUF shards require **74.36 GiB** with the lab reserve.
Adding the published engine's installed size and adapter raises the
lower bound to **75.78 GiB**, before repacking and client scratch. E:
had about 12.7 GiB free during the check. Local Flash-Next generation
still requires the full source weights and fresh RAM/VRAM admission.
[Verified restore pins](2026-12-10-flash-q2-remaining-shard-rotation.json)

The standalone CLI staging attempts reached the existing **12.5 GiB**
volume floor and removed their partial files. The final byte-preserving
compression reclaimed another **31.35 MiB** after the second attempt.
E: then had **12.77 GiB** free. A later staging window recovered more
space and installed the verified main executable and its pinned DLLs.
[Installation and runtime controls](2026-12-15-flash-loop-frontend-replay.md)

LFM3 Q4's first arm finished **596** waiting samples without a launch.
Its peak was **4.22 GiB** available RAM against the **5.25 GiB** entry
requirement. The separate LFM3 Q6 file check also deferred. HotRod
verified both outcomes and started monitoring the direct lookup arm.
The recorded post-handoff sample had **1.88 GiB** available RAM.

## Separate NInfer option

NInfer publishes a Windows SM86 engine and a converted overlay. The source
checkpoint and sidecar in its documented conversion match the Strata
inputs byte-for-byte. Its Q2 artifact, smaller IQ4_NL lookup and converted
adapter require about **65.4 GiB** for the three files, or **77.9 GiB** with
the current reserve before installing the runtime. Use the Q2 model with
512 experts. The separately pruned Coder IQ1_M has 256 and the publisher
documents that its router shape rejects this adapter. Defer NInfer until
the stock Strata/loop comparison has a matched local baseline.
[NInfer adaptation and benchmark](https://github.com/iamwavecut/ninfer-all/blob/ac56427dc3eea85d9e438581cfc471946e206515/docs/looped-qwen.md#flash-next-measurements)
· [Windows release](https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-14.7)
