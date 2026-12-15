# Qwen3 0.6B Q4 matches the frozen event input

**Follow-up.** This Q4 window ended with zero requests. The serial standalone
Q8 profile later produced a complete reply and scored 1/12 on the exact
event task. [Q8 comparison and handoff](2026-12-15-qwen3-q8-event-result.md)

The standalone Q4 retry observed **1,348 samples** after the Bolt canvas
window closed. It peaked at **3.74 GiB available RAM** against its
4.75 GiB floor and sent zero requests. The same prompt, CPU runtime and
90-second case deadline remain registered for a future qualifying window.
[Serial closeout](2026-12-15-qwen3-q8-event-reasoning-controls.md)

The installed Q4_K_M file rendered the same event-reconciliation prompt as
Q8_0 and produced the same **341 token IDs** in the native CPU tokenizer.
Both vocabulary jobs used llama.cpp b11838. The Q4 file's SHA-256 matched
the published artifact. A 2,048-token slot leaves **555 tokens** beyond the
1,024-token answer allowance and the 128-token margin. The prompt asks for
a complete Python implementation and twelve behavior groups grade the
unchanged source. [Prompt and contract](../benchmarks/checks/event-reconciliation-v1/README.md)
· [Pinned Qwen3 files](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/tree/50968a4468ef4233ed78cd7c3de230dd1d61a56b)

| Step | Result |
|---|---|
| Wrapped tokenizer trial | 150 checks. Available commit peaked at 11.88 GiB against a 12 GiB entry floor, so no child ran. |
| Separate native renderer | Exact Q8 prompt SHA-256, closed Job, 0.203 s. |
| Separate native Q4 tokenizer | Identical token IDs, 0.453 s and 62.97 MiB peak Job commit. The vocabulary pass skipped model tensors. |
| Q4 coding case | Dedicated observer started on the measured 2K CPU profile and waits for its own resource checks. |

The native coding case reuses the prior Q4 deployment with llama.cpp
b13016 CPU, q8_0 K and V in RAM, one 2K slot, batch and microbatch 16,
four threads, a 0.75 GiB resident limit and reasoning off. It collects the
event prompt with a 90-second request deadline and a 180-second owned Job.
It needs two samples at 4.75 GiB or more available RAM, 8 GiB available
commit, and 12.50 GiB free on E:. The registered window yields at 5.10 GiB
to preserve the existing scheduling band. Tandem's retry closed before starting a compiler
after 958 checks. Its peak was 12.22 GiB against 12.25 GiB required.
HotRod can lend the slot only while its exact observer is still prelaunch.
A claim rechecks ownership, current headroom and the Windows event record.
[Previously measured Q4 deployment](2026-12-12-qwen3-06b-q4-compact-native-three-cases.json)
· [Resource and byte receipts](2026-12-15-qwen3-q4-event-ready.json)

The Q4 weights already reside on E:. Using them avoids a transfer and
makes it possible to score the first event reply during a smaller memory
window. The earlier Q8 event window needed 13 GiB available commit and
expired before inference. A quantitative weight-precision comparison still
requires running both files with the same b13016 generation settings and
grading their complete responses. This checkpoint adds exact input and
ownership evidence. The event score and model rank remain open.
[Earlier Q8 admission](2026-12-14-event-pilot-lfm3-window-registration.md)
