# Bolt 74B vision projector precision and compatibility

**15 December follow-up.** The Windows CPU now has a complete learned
head comparison using NVIDIA's BF16/F32 reference ranges and the installed
Q8_0 package. All three full output vectors retained the same 16 largest
absolute channels. The follow-up also verified identical Dario and
AtomicChat tensor payloads. [Complete precision and payload results](2026-12-15-bolt74-projector-mlp-precision.md)

**Installed.** The AtomicChat projector is on E: and passed full-file
SHA-256 verification. Lossless compression recovered **491.45 MiB**
across **325** historical evidence files. Every original file kept
its bytes and identity. The transfer resumed from two guard-stopped
partials and finished with **12.56 GiB** free. No model weights were
removed. [Installation and archive receipts](2026-12-14-bolt74-q8-projector-installation.json)

Two pinned Q8_0 projectors reduce the vision file from **1,733,692,736
bytes** to about **966.9 MB**. AtomicChat's file saves **731.25 MiB**.
With the official text weights already installed, the Q8_0 projector
needs **13.40 GiB** free including the existing 12.5 GiB reserve. At the
range-check snapshot it needed **426.46 MiB** more before any transfer
margin. The NVIDIA BF16/F32 route still needs **14.11 GiB** free.
[AtomicChat Q8_0 artifact](https://huggingface.co/AtomicChat/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/blob/c97139a87ff245eab583c457f411101ba11dd906/mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Q8_0.gguf)
· [Dario Q8_0 artifact](https://huggingface.co/darioooooo0o/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/blob/b739f8c7c5484413ae3e55e6da8383f0f2570cee/mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-Q8_0.gguf)
· [NVIDIA artifact](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF/blob/e0fecb69cb3e4c5e8a056fa2aec98c78e91246/mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB.gguf)

Both Q8_0 headers replace NVIDIA's **192** separate Q, K, and V weight
and bias descriptors with **64** fused descriptors across 32 layers.
The shared position table adds one trailing singleton dimension. Both
retain the same vision geometry and omit the extra
`clip.vision.nemotron_omni` flag. The pinned CPU source selects the
projector through `clip.projector_type`, has a fused Q/K/V path in the
vision transformer, and resizes positional embeddings using their
leading dimensions. These source checks make the Q8_0 layout a viable
candidate for a native qualification.
[Header, source, and byte-range evidence](2026-12-14-bolt74-q8-projector-header-and-row-check.json)

The three Q, K, and V samples from layer 0 and three from layer 31 had
**0.9999667–0.9999843 cosine similarity** with the corresponding
official BF16 rows. Relative L2 error was **0.56–0.82%**. The two Q8_0
files yielded identical bytes on all six attention rows and the sampled
position row. The position row matched the official file exactly. The
sample supports the expected fusion order. The assets have different
full publisher hashes and the comparison covers seven rows per file.

The pinned CPU libraries also multiplied the six exact rows read from
the installed Q8_0 file using two authored activation vectors. All
12 outputs matched the direct floating-point dot products within
**2.88 × 10⁻⁵** absolute error. GGML recognized the position descriptor
with its singleton trailing dimension as a matrix. This qualifies
the sampled native operator. Full vision encoding remains open.
[Native CPU row results](2026-12-14-bolt74-q8-projector-installation.json)

Pair the installed projector with the exact installed NVIDIA text
artifact on the pinned CPU runtime. All nine frozen payloads still
match their prompt and attachment hashes. The Q8_0 vision worker is
queued after HotRod. It uses one 4K CPU slot and will run omitted,
diagnostics, and unrelated-image cases first with thinking off, then
compare the other effort settings. It requires 8.625 GiB available
RAM and 13 GiB available commit before load. Record image encoding, projector and KV
placement, peak RAM and commit, and exact screenshot facts. Keep the
NVIDIA projector as the matched higher-precision benchmark when it
fits. [Prepared screenshot cases](2026-12-12-bolt74-vision-packet-and-projector-storage-preflight.json)

LFM3's window closed before load. It recorded three individually
eligible samples among 596, with zero consecutive pairs. Stock
Qwen4 accepted that terminal receipt and owns the next admission.
HotRod follows stock Qwen4, then Bolt vision. [Handoff receipt](2026-12-14-bolt74-q8-projector-installation.json)
