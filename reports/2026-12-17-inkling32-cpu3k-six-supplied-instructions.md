# Inkling Compact32 six-file delivery at 3K

Inkling received the six exact instruction files and used its entire
reply allowance in both runs. Removing the response schema made no
difference to the generated reasoning or visible answer in this pair.
The requests qualify prompt delivery. Fact recall, citation accuracy
and saved edits remain ungraded.

| Request | Input | Output used | Prefill | Wall time | Decode | Visible answer |
|---|---:|---:|---:|---:|---:|---|
| Typed final | 1,796 tokens | 384/384 | 280.33 s | 481.77 s | 1.90 tok/s | 0 characters |
| Schema-free final | 1,796 tokens | 384/384 | 278.91 s | 480.75 s | 1.90 tok/s | 0 characters |

Both requests shared the same rendered token vector, CPU-only Compact32
weights, 3,072-token slot, F16 K/V, minimal effort and a requested
128-token reasoning budget. The engine activated that budget once and
reactivated it twice in each request. The three reasoning spans still
used the full reply allowance. Both responses ended with `length` and
contained the same 1,027 reasoning characters, verified byte for byte.
The reasoning SHA-256 is
`e45b18d5ac1de62f203c2fbec8044ddfaefb978db9012777818860f1c3576063`.
No tool call or write was executed in this supplied-file replay.

The engine allocated 296 MiB of CPU K/V across two buffers. Across 796
samples, process working set peaked at 1.50 GiB and private memory at
0.984 GiB. Available system RAM reached a low of 5.82 GiB and available
commit 10.23 GiB. The owned process closed and the captured hardware event
history was unchanged. These process counters measure residency and
private allocation. The weight file and OS-backed pages have separate
accounting.

The next one-field controls hold the verified input and schema constant.
The first reduces the per-block budget to 32 with the same 384-token
reply allowance. The second keeps 128 and increases the reply allowance
to 768. This checks whether the reasoning budget can leave room for a
complete answer on the same fixture.

[Machine-readable results](2026-12-17-inkling32-cpu3k-six-supplied-instructions-native.json) ·
[Typed sampler observation](2026-12-17-inkling32-typed-output-limit-observation.json) ·
[Matched follow-up registration](2026-12-17-inkling32-linked-budget-output-registration.md)
