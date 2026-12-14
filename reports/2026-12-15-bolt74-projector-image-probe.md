# Bolt 74B Q8_0 projector image probe on Windows

The exact CPU image probe compiled and linked in separate single-process Windows Jobs. All **23 required exports** were present in the installed b13016 DLLs. This prepares a direct test of the projector with the frozen 390 × 844 canvas screenshot and a vocabulary-only GGUF. The earlier result of **312 image positions** comes from the source-based geometry calculation. A kernel pass and a model-generated answer have separate acceptance checks. [Probe source](../experiments/cpu-memory/bolt_projector_image.cpp) · [Earlier geometry and vocabulary checks](2026-12-14-bolt74-projector-fit-allocation-and-image-budget.md)

| Step | Result | Limits and evidence |
|---|---|---|
| Retry the projector memory estimator | 107 samples, zero launches | Physical RAM peaked at 4.5311 GiB available. Available commit peaked at 11.9651 GiB, 35.8 MiB short of the 12 GiB floor. The retry kept the previous admission profile and allowed 1.5 GiB for the estimator because the first run requested a 922.10 MiB buffer. Total projector reservation is still unmeasured. |
| Build the image probe | MSVC 14.50 and Windows SDK 10.0.26100 completed | The developer-shell build hit its deadline. Direct MSVC produced the COFF object and reported that it could not spawn the linker under the one-process limit. Launching the linker as a separate bounded Job succeeded. Both the process and the Job closed. |
| Check the image probe's DLL interface | 23 of 23 exports verified | The probe binds the pinned CPU DLL directory. It takes the exact synthetic PNG, its pinned vocabulary and the installed Q8_0 projector. |
| Run the frozen canvas through the native projector | 61 samples, zero launches | Peak available RAM was 4.2891 GiB and peak available commit was 11.8453 GiB. No sample met both entry conditions. [Exact receipts and thresholds](2026-12-15-bolt74-projector-image-probe.json) |

The image Job accepts two samples at **4.6 GiB physical RAM available** and **12 GiB commit available**. It has a 2 GiB process and Job cap and uses one CPU thread at the default image limit. The probe reports actual image positions and boundary markers. It then checks that each embedding value is finite and that the result contains at least one nonzero value. As a follow-up, the 1,360 × 670 diagnostics screenshot checks the higher 903-position estimate. The full 74B screenshot task still needs its existing **8.625 GiB RAM / 13 GiB commit** admission and genuine replies with the image present, omitted and replaced. [Full-model profile](2026-12-14-bolt74-q8-projector-installation.json)

## Fit retry after standalone Qwen3 Q8

A new window met the original admission requirements after the Qwen3 Q8
Job closed. The pinned estimator advanced past the allocation that failed
previously and used **1,480,785,920 bytes** of peak Windows Job commit.
The probe then rejected a reservation with a null device pointer. In the
pinned ggml source, the default CPU buffer type has a null device pointer.
The MTMD loader uses the buffer type's device as the accounting key for
weight bytes. The probe now counts this host entry separately while still
rejecting named devices of other types. The failed run closed its owned
Job and produced zero fit rows. [Updated estimator source](../experiments/cpu-memory/bolt_projector_fit.cpp) · [Q8 handoff](2026-12-15-qwen3-q8-event-result.md)

The corrected estimator compiled and linked in separate bounded Jobs,
then returned both fit estimates after two qualifying samples. Its native
Job exited successfully, with **1.379 GiB** of peak commit.
[Build and native receipts](2026-12-15-bolt74-projector-image-probe.json)

| Image token flag | Effective limit | Reported host weights | Reported CPU compute | Total reservation |
|---|---:|---:|---:|---:|
| Default | 2,116 | 922.10 MiB | 289.59 MiB | 1,211.69 MiB |
| Explicit 1,024 | 3,328 | 922.10 MiB | 0 MiB | 922.10 MiB |

Keep the default flag for the screenshot tests. Passing 1,024 raised the
effective limit in this revision and the estimator returned zero for the
CPU compute entry. Treat that zero as an unmeasured compute cost for the
custom setting. The corrected fit results establish byte estimates and
the discrepancy in effective limits. The separate encoder Job is queued
to measure a real forward pass.

The pinned image preprocessor later reproduced both estimated grids on the
frozen PNGs. A larger tiled input demonstrated that the explicit flag also
increases the positions used for actual pixels. [Native image resize](2026-12-15-bolt74-native-image-preprocess.md)
