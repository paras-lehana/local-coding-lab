# HotRod tokenizer and linked CUDA storage

Two immutable Qwen4 sources, the installed GGML Q4_K_M and the publisher's
Unsloth Q4_K_XL prefix, exported **248,320 tokens** and **247,587 merges**.
Four tokenizer files matched byte for byte. The chat templates have
different bytes. All **nine** round-trip fixtures produced the same
token IDs, and **six** Jinja controls produced identical prompt bytes.

The four controls with an assistant history produced different
assistant generation spans. The installed template puts prefilled
thinking tags outside the assistant generation block, while the
publisher template includes them inside it. Pin the original template
for each deployment and verify the effective prompt again on the
native request. These controls compare formatting and tokenization
without loading full model weights or generating new answers.
[Exact tokenizer and Jinja results](2026-12-14-hotrod-tokenizer-and-linked-capacity.json)

An independent follow-up compressed one b13016 CUDA library record
with **two enumerated aliases**. Both aliases kept the same file ID
and bytes, and file allocation fell by
**231.45 MiB**. The drive
temporarily reported less free space over that interval, causing
the next library check to defer under its full-size contingency.
The deployment's active runtime was outside this scope.

At the next check E: had **12.93 GiB** free, about
**1.04 GiB** below the installed pack's reserve plus dense data
before side files. A separate scoped observer checks the remaining
three verified library groups against the live LFM3 wait and current
disk space. Its pack target includes **32 MiB** for side files. The
tested installed tokenizer export itself occupies **10,094,990 bytes**.
Native pack creation and Windows inference remain open.
[Disk reserve recovery](2026-12-14-hotrod-disk-reserve-recovery.md)
· [HotRod pack preflight](2026-12-14-hotrod-qwen4-windows-packer-preflight.md)
