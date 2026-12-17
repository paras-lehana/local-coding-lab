# Bonsai CPU KV reservation and repeat reuse at 8K

Two server context checkpoints cut an exact 157-token follow-up from
**67.20 to 21.13 seconds** on this PC. The runtime restored **153 of 157
tokens** and evaluated four fresh tokens. The model returned exactly
`READY` in all six requests. Both 8K runs used the same CPU binary,
stock Q2_0 artifact, one F16 slot, prompt payloads and 2.5 GiB resident
cap. The planned server flag change was `--ctx-checkpoints 0` to `2`.
[Checkpoint-off evidence](2026-12-17-bonsai-stockq2-context-8k.json) ·
[Two-checkpoint evidence](2026-12-17-bonsai-stockq2-context-8k-checkpoints2.json)

| Same 8K request | Checkpoints off | Two checkpoints |
|---|---:|---:|
| Short cold greeting | 11.23 s | 23.25 s |
| Longer cold request | 68.70 s | 78.19 s |
| Exact repeat | 67.20 s | **21.13 s** |
| Repeat reused / freshly evaluated tokens | 0 / 157 | **153 / 4** |
| Repeat native prefill | 64.14 s | **13.98 s** |
| Max sampled process private memory | 1.36 GiB | 1.65 GiB |
| Minimum available physical RAM | 4.71 GiB | 3.81 GiB |
| Minimum available commit | 8.60 GiB | 7.43 GiB |

The runtime reserved **256 MiB of attention KV at 4K** and **512 MiB at
8K** before generation. It separately reserved **149.62 MiB of recurrent
state at 8K**. In the checkpoint arm, each saved state reported **149.626
MiB**. The measured increase in maximum private memory was about
**299 MiB**. The same 2.5 GiB resident ceiling held in both runs. System
available RAM and commit also reflect other open applications, so the
process peak and native checkpoint sizes better isolate this change.
[Earlier 4K native allocation](2026-12-17-bonsai-stockq2-greeting-native.json)

Filling a larger slot uses more of its reserved memory. Growing the
configured slot can reserve more memory before the first request. In
this hybrid model, holding attention KV did not give an earlier
recurrent state to roll back to. With zero checkpoints, the exact
repeat matched every prompt token but the engine forced a full prefill.
With two checkpoints, the engine restored an earlier recurrent state
and reused the matching prefix. This test covers reuse in one running
server. Reuse after restart, a changed turn, and a long editor workflow
still have separate validation cases.
[Server implementation at the tested upstream revision](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-context.cpp#L3879-L3902)
