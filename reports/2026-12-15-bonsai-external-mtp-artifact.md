# Bonsai 2.5 27B external MTP artifact

**Loader follow-up.** Prism accepted both files with allocation disabled,
and the external file built a standalone 1,024-token MTP context.
The target's dry context reservation stopped at an allocator assertion
with and without the draft present. Allocated paired inference remains
open. [Native loader results](2026-12-15-bonsai-prism-noalloc-loader.md)

The installed Bonsai PTQ1_0 base now has a separate, verified **769 MiB**
MTP draft. Keeping the base and this draft consumed **5.05 GiB less**
additional disk space than keeping the base beside a full inline-MTP
GGUF. The base still matches the publisher checksum. E: had **13.33 GiB**
free after assembly, above the 12.50 GiB reserve.
[Artifact, source and native parser receipts](2026-12-15-bonsai-external-mtp-artifact.json)

## What the file contains

| Part | Verified evidence |
|---|---|
| Base tensors | The original PTQ1_0 token embeddings, output projection and output norm, each verified byte for byte against the installed base |
| Draft layer | All 15 tensors from the publisher's layer 64, transferred in 15 exact HTTP ranges totaling 227.91 MiB |
| Metadata | 48 fields preserved byte for byte, including the tokenizer. The Hadamard forward-weight list contains only the retained output projection. |
| Installed file | Ternary-Bonsai-2.5-27B-PTQ1_0-external-MTP-lab.gguf, 806,300,448 bytes |
| Native parser | The installed Prism GGUF library read all 18 tensor names, offsets, types and sizes without allocating model tensors. Its Windows Job closed after 0.32 s with 42.97 MiB peak commit. |

The builder verified the full 5.99 GB base first. It preserved the
publisher's tensor bytes, rewrote the directory to reference the compact
layout, and verified each output tensor and the assembled file after
writing. The artifact's SHA-256 is
`04b40f5fba2ad038b744b7b17feee9d0376d3f73422164d486a2ab4f17a99174`.
Unlike the publisher's inline model, the new file omits the target's
64 trunk layers. The pinned loader allows those layers to be absent in
an MTP-only file, and its external-draft route creates a separate MTP
context. The loader still needs a full paired model test.
[Pinned model loader](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/src/llama-model.cpp#L4048-L4067)
· [Pinned external context route](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/common/speculative.cpp#L4248-L4283)
· [Pinned publisher weights](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf)

## Next matched runs

Use the same installed PTQ1_0 base in each arm. Start with one CPU-only
4K slot and the same f16 KV, source messages, sampler and deadline.
Use a fresh reviewed native admission window. The interrupted GPU30
q8_0 profile has its own stopping record and stays outside this comparison.

| Condition | Setting to verify | Evidence required |
|---|---|---|
| Plain | `--spec-type none` | Greedy token sequence and exact final answer |
| External head loaded, drafts blocked | `--spec-type draft-mtp --spec-draft-model <artifact> --spec-draft-depth-max 1 --spec-draft-n-max 1` | Draft path loaded, zero attempts on a longer prompt, same greedy result |
| One proposed token | Same external draft, depth max 0 and n-max 1 | Nonzero proposal counts, accepted tokens and time to correct code |
| Three proposed tokens | Same external draft, depth max 0 and n-max 3 | Acceptance, RAM and VRAM peaks, final code tests and changed-file accuracy |

Keep the draft window identical across the three loaded arms. Compare the
external and original inline placements separately when the full inline
file can be staged. The artifact and native header check supply zero
generation or quality results.
[Existing inline controls and stopping scope](2026-12-14-bonsai-complete-mtp-draft-and-controls.md)
· [Pinned runtime flags](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/common/arg.cpp#L4240-L4389)
