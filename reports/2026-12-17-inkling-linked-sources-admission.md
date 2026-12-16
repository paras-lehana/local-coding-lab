# Inkling linked instructions and GPU admission

The Compact32 CPU launcher verified all six line-numbered tool returns
against the frozen instruction files. The actual Inkling template
rendered the typed-final packet to **1,796 input tokens**. Keeping the
same 384-token output budget requires 2,180 positions. The 2,048-token
slot was **132 tokens short**. The Job closed with unchanged monitored
Windows events after rendering and tokenizing the packet. It sent zero
generation requests.
[Exact input and closure pins](2026-12-17-inkling-linked-sources-admission.json) ·
[Same six sources on Qwen3](2026-12-16-qwen3-q8-six-supplied-f16-native.md)

The next arm uses **3,072 context tokens** with the same Compact32
GGUF, six supplied files, 384 output tokens, minimal effort and a
128-token reasoning cap. It checks the typed render against the 2K
calibration before sending the request. The paired original-cue request
preserves the sources and removes the response schema. The archived
Qwen3 control had thinking disabled. This is a comparison of observed
serving profiles. Source inventory, typed facts and exact citations will
be graded separately. The supplied-file case has no live tool execution.

The 3K Job launched at 03:06 IST and sent the typed-final request. Its
render hash and 1,796-token vector matched the 2K calibration. Native
prefill was still running at the 03:10 observation, with roughly
**1.50 GiB process working set** and **6.20 GiB available physical RAM**.
The grade requires a complete final reply and verified Job closure.

The patched Strata borrower passed three consecutive capacity samples.
After model verification and the final ownership checks, available RAM
fell from **8.020 GiB to 7.986 GiB**. Commit was **11.502 GiB** and
dedicated VRAM was **6,260 MiB**, so the **8 GiB host RAM floor**
prevented process creation. This run has no evidence of the patched
loader's peak memory or whether the GPU can generate with it.
The next patched admission will complete the weight hash before the
consecutive memory samples and revalidate the file at launch. All
resource floors carry forward.
[Patched Windows build](../experiments/strata/inkling-gguf-section1-borrow.md) ·
[Signed binary's earlier startup stop](2026-12-17-strata-inkling-cuda-host-memory-stop.md)

The successor waits for the 3K Job to close and verify its grading
receipt. A synthetic admission control reproduced the last-moment RAM
miss, then verified that the controller returned to sampling under the
same floors. A separate Windows file control showed that a read-only
hold permits ordinary reads and an unbuffered hash while denying writes.
Both controls ran without starting an inference process.
