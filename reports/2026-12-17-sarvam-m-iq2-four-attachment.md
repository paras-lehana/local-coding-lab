# Sarvam-M IQ2_XS on the four-file coding benchmark

The 24B model received the same four synthetic files and task as Inkling. The CPU-only profile used one 4K slot, F16 K/V in RAM, four threads, a 3.5 GiB working-set target, thinking off, a 2,048-token output allowance and the 1,200-second deadline. Native rendering verified the actual source bytes. The prompt used 478 tokens and took 93.32 seconds to prefill. The reply began at 93.40 seconds and finished normally in 347.97 seconds with 86 tokens at 0.334 tok/s. Windows had 8.27 GiB available RAM and 11.38 GiB commit at load. The minima were 4.22 and 10.09 GiB. The owned Job closed with matching event snapshots. [Native capture and source screening](2026-12-17-sarvam-m-iq2-four-attachment-native.json)

The full reply failed the raw Python contract. It opened an unclosed Markdown block with the filename as its language label. The lines after that header reused the starter's shallow copy and skipped new keys. They did change recursive assignment and preserved false and empty values.

The exact Python text following the header passed **1/6** groups in an independent WASI diagnostic. It passed false/empty values and failed deep isolation, dictionary/scalar collisions, rejecting invalid roots, nested defaults and unknown keys, and repeated calls. The grader ran those unchanged lines and checked both original positive and negative controls. The full reply keeps its syntax failure and no unmodified-output behavior grade. [Fragment diagnostic](2026-12-17-sarvam-m-four-attachment-fragment-diagnostic.json)

| Model and profile | First visible | Total | Outcome |
|---|---:|---:|---|
| Inkling Compact32, cap32 CPU F16 | 100.67 s | 311.70 s | Raw Python, 6/6 |
| Bolt E4B Q4, thinking off | 10.73 s | 379.70 s | Raw Python, 6/6 |
| Bonsai 2.5 PTQ1_0, one proposal | 368.91 s | 789.98 s | Raw Python, 6/6 |
| Sarvam-M 24B IQ2_XS, thinking off | 93.40 s | 347.97 s | Raw syntax failed. Exact fragment diagnostic 1/6 |

The binary thinking-off profile still has a useful exact Hindi literal result. An isolated higher-precision or thinking-on run needs the same input and an unchanged output allowance before attributing this coding failure to quantization or effort. The next supported quality checks are source precedence, filename preservation and higher-precision code under the same contract. [Sarvam-M model record](../docs/model-research/2026-12-10/sarvam-m.md)
