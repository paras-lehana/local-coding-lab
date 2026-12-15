# Bolt 74B Q8_0 screenshot preprocessing on Windows

The pinned MTMD preprocessor reproduced the **312** merged positions for the frozen canvas and **903** for the diagnostics screenshot. At both settings, it decoded the exact PNGs, resized them, and produced finite, nonconstant normalized pixels. The larger tiled canvas exposed the flag difference at runtime. The default resizes it to **2,090 positions**, while explicit 1,024 leaves **2,223 positions**. Keep the default setting for the full 4K screenshot trial. [Exact inputs, builds, and native receipt](2026-12-15-bolt74-native-image-preprocess.json)

| Case | Input dimensions | Default dimensions | Default positions | Explicit 1,024 dimensions | Explicit 1,024 positions |
|---|---:|---:|---:|---:|---:|
| Frozen canvas replacement | 390 × 844 | 384 × 832 | 312 | 384 × 832 | 312 |
| Frozen diagnostics | 1,360 × 670 | 1,376 × 672 | 903 | 1,376 × 672 | 903 |
| Tiled canvas | 1,824 × 1,248 | 1,760 × 1,216 | 2,090 | 1,824 × 1,248 | 2,223 |

The probe loaded GGUF metadata, including the native patch size, merge factor and pixel bounds. It compiled and called the actual pinned b13016 dynamic image preprocessor. For Nemotron Omni's still-image layout, each merged 32 × 32 square contributes one position. The tiled case repeats pixels from the frozen canvas and crosses the default area boundary. This tests whether the custom flag admits more image positions from the same pixels on this revision. The larger case consumed **133 extra positions** with the custom flag. [Probe source](../experiments/cpu-memory/bolt_projector_preprocess.cpp) · [Fit results for both flag settings](2026-12-15-bolt74-projector-image-probe.md)

All four final build and execution Jobs closed successfully. The native resize Job took **0.297 seconds**, including Job cleanup, and reached **45.20 MiB** of peak commit across the six cases. Actual image embeddings, the full 74B answer and the vision quality grades remain open. The canvas encoder needs **4.6 GiB available RAM and 12 GiB available commit** before it starts. A standalone Qwen3 Q4 event trial is queued after that encoder closes. [Standalone Q4 profile](2026-12-15-qwen3-q4-event-ready.md)

The later full canvas encoder window recorded **1,346 samples**, peaked
at **4.57 GiB available RAM**, and ended before creating a native process.
[Serial closeout](2026-12-15-qwen3-q8-event-reasoning-controls.md)

## Safe RAM check

One working-set trim on the verified, sleeping Qwen3 Q4 controller reduced
its resident memory from **39.97 MiB to 1.08 MiB** after nine seconds.
Its private commit stayed at **29.14 MiB**, and it remained queued.
Available system RAM changed by only **4 KiB** in the immediate sample.
The later host samples include other Windows activity, so the process
measurement gives the clearer result. No process was closed. A separate
399-sample observer watched for a trim close enough to admit the Bolt
encoder. It recorded zero eligible samples and made zero trim calls.
[RAM observations](2026-12-15-bolt74-native-image-preprocess.json)
