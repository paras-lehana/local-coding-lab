# Bonsai 2.5 27B complete MTP draft comparison

The **238,983,168-byte draft payload** is identical in the publisher's
PTQ1_0-MTP, PQ2_0-MTP and Q2_0-MTP files. All **15 complete tensor spans**
also matched individually. The lab hashed 45 checked HTTP ranges from the
immutable publisher revision. The reads included the quantization blocks,
F32 tensors and alignment bytes. [Exact ranges and hashes](2026-12-14-bonsai-complete-mtp-draft-and-controls.json) ·
[Pinned GGUF release](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf)

The installed plain PTQ1_0 file passed its full publisher checksum. Its
**851** backbone tensor descriptors also matched the MTP directory in
relative offset, shape and type. Concatenating the publisher MTP header,
**5,982,713,856** bytes from the existing local backbone and the ranged
draft reproduced the exact publisher SHA-256 of the **6,232,818,944-byte**
MTP GGUF. The verification streamed the file through a hash, using
**243.91 MiB** of remote data. It needed no space for a second GGUF.
Materializing the combined file beside the original still requires the
normal disk allowance. [Reconstruction and source pins](2026-12-14-bonsai-complete-mtp-draft-and-controls.json)

## How to run the draft comparison

Use the exact same MTP file in four fresh sessions. Pin the seed, rendered
effort, input bytes, context, batch and device. Use a greedy short control
and instruction-heavy code and changed-file turns. Require actual loaded
draft state and server counts before interpreting speed or quality.

| Measured case | Prism b12303 settings to verify | Why run it |
|---|---|---|
| Normal plain decode | `--spec-type none` | Establish the deployed baseline from this exact GGUF file. Record whether the loader skipped the head. |
| Head loaded, generation drafting blocked | `--spec-type draft-mtp --spec-draft-n-max 1 --spec-draft-depth-max 1` with a prompt longer than one token | Measure head and context overhead separately. Check that attempted draft tokens stay at zero. Use the same explicit draft window in all head-loaded cases so the depth cutoff does not also shrink the configured draft context. |
| Draft one token at a time | `--spec-type draft-mtp --spec-draft-n-max 1 --spec-draft-depth-max 0` | Measure verified acceptance and total time with the smallest active draft. |
| Draft up to three tokens | `--spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-depth-max 0` | Measure changes in acceptance, prefill, output and time to correct code. |

The source registers a zero token cap, and its MTP loop can append a token
before checking that cap. Use the explicit `none` mode for the plain
baseline. `--spec-draft-depth-max` limits the sequence length at which the
server attempts drafts. `--spec-draft-window` separately controls how much
draft history stays in its context. After the four matched cases, hold the
three-token cap fixed and vary the window to measure memory and acceptance
on long turns. These settings were checked in source. Native timings and
coding scores remain open. [Pinned server gate](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/tools/server/server-context.cpp#L554-L594) ·
[Pinned MTP loop and draft context](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/common/speculative.cpp#L3290-L3320) ·
[Project draft settings](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/SPECULATIVE.md#bonsai-25-27b-built-in-mtp-draft-head-default-where-it-pays)

The explicit external draft path loads a separate model. In the shipped
Qwen3.5 MTP graph, this file's draft layer uses the model's root token
embedding and output weights. Those two PTQ1_0 tensors, output norm and
the draft payload require **795,240,448 bytes** before the GGUF header or
packing scratch. E: is NTFS, so the documented ReFS block-clone path is
unavailable. Treat extracted-head loading or storage sharing as a separate
runtime change with its own tests. [Pinned graph](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/src/models/qwen35.cpp#L724-L756) ·
[Windows block cloning](https://learn.microsoft.com/en-us/windows/win32/fileio/block-cloning)

The first checksum reconstruction reached its host-pressure guard during
header inspection. The completed retry retained the same guard and skipped
retaining the tokenizer arrays. It performed aligned reads in a 4 MiB
buffer, with a separate 352-byte tail read. The local pass took **17.87 s**.
Both weighted observers kept their reservations. No native model request
ran during the verification.
