# Qwen3.5 0.8B coding from four exact attachments

**Q4, Q6 and Q8 all returned the original buggy function and passed 0/6
behavior groups.** The earlier read-only review favored Q6 at 2/6, compared
with Q4 at 0/6 and Q8 at 1/6. This run changed the question to request the
complete fixed source file. The four attachments retained their exact bytes.
All three replies preserved the signature and contained Python fences. Their
syntax trees matched the buggy source. Q6 and Q8 returned identical text.

| Weight quant | Input | Output | First visible | Complete | Behavior |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 501 tokens | 87 tokens | 2.78 s | 5.64 s | 0/6 |
| Q6_K | 501 tokens | 87 tokens | 3.95 s | 7.61 s | 0/6 |
| Q8_0 | 501 tokens | 87 tokens | 3.58 s | 8.64 s | 0/6 |

The isolated test independently failed nested defaults and unknown keys,
falsy replacements, dictionary/scalar changes, mutable isolation, repeated
calls and invalid roots. The authored reference passed all six groups.
The unchanged original failed all six. Each candidate was evaluated without
modifying the code inside its fence. All three failed the requested
source-only format.

The first Q4 attempt stopped at 4.137 GiB available RAM against the 4.25 GiB
load floor and sent zero requests. The retry waited for 4.4 GiB at the
observer's claim, then loaded at 4.375 GiB available RAM and 6.122 GiB
available commit using the same load floors. The CPU server ran one 2K
slot with q8_0 K/V, disabled thinking and a 1 GiB working-set ceiling.
All three Jobs closed empty, the observed Windows event inventories matched,
and the weighted observer resumed between runs. Native rendered prompt
bytes and token IDs matched across all three deployments.

**Next model, LFM3 1.7B Q4.** The same question and source bytes rendered to
499 tokens on LFM3. With a 128-token reasoning budget, visible text began
after 14.70 s. The model restated several requirements inside an unfinished
Python docstring and spent the full 1,024-token allowance in 79.66 s. The
2,048-token retry retained the original visible prefix and streamed through
148.27 s. The host RAM guard stopped it at 3.029 GiB available against its
3.25 GiB running floor. The follow-up added an explicit instruction to omit
comments and docstrings while keeping the original output budget. It reached
1,024 tokens in 85.02 s. Its first Python fence had a syntax error on line 14,
and a later fence repeated the prose contract. All three LFM3 runs remain
without a behavior grade.
[LFM3 1,024-token result](2026-12-16-lfm3-q4-attachment-implementation.json)
· [LFM3 2,048-token guarded stop](2026-12-16-lfm3-q4-attachment-implementation-output2048.json)
· [LFM3 source-only wording control](2026-12-16-lfm3-q4-attachment-implementation-source-only.json)
· [Current configuration matrix](2026-12-16-experiment-tables-lfm3-q4-attachment-implementation-source-only-v1/index.md)

These are direct API implementations. The changed-rule editor conversation,
its actual file reads and its second saved edit remain separate checks.

LFM3 Q6's first implementation window closed after 133 samples with zero
requests. The retry kept the same input and native settings. Across 127
samples, available RAM peaked at 3.570 GiB against the 5.0 GiB load floor.
The retry also sent zero requests. Two later windows admitted the same
native request at different working-set limits. Both used the same
499-token serialized input, 4K CPU f16 K/V, 128 reasoning tokens and
1,024-token output cap.

| Resident cap | Free RAM at load | First visible text | Last fragment | Visible characters | Free RAM at stop |
|---|---:|---:|---:|---:|---:|
| 1.25 GiB | 7.529 GiB | 82.08 s | 303.80 s | 1,656 | 3.099 GiB |
| 1.50 GiB | 7.256 GiB | 31.30 s | 125.09 s | 3,542 | 3.073 GiB |

The 1.50 GiB run emitted an exact match for the entire 1,656-character
opening of the first reply by 70.47 s, about **4.31× sooner**. Both replies
stopped below 3.25 GiB available RAM and remain without a complete coding
grade. Both owned Jobs exited and the monitored event inventories matched
their preflight snapshots. Host memory drifted during the runs. The shared
prefix measures observed delivery time for this workload.
[Q6 admission evidence](2026-12-16-lfm3-q6-implementation-admission-retry.json)
· [Early admission closeout](2026-12-16-lfm3-q6-implementation-admission-closed.json)
· [1.25 GiB native result](2026-12-16-lfm3-q6-attachment-implementation.json)
· [1.50 GiB native result](2026-12-16-lfm3-q6-attachment-implementation-ws15.json)
· [Matched ledger](2026-12-16-lfm3-q6-attachment-implementation-residency-adoption.json)

[Q4 exact run and isolated grade](2026-12-16-qwen35-q4-attachment-implementation.json)
· [Q6 exact run](2026-12-16-qwen35-q6-attachment-implementation.json)
· [Q8 exact run](2026-12-16-qwen35-q8-attachment-implementation.json)
· [Complete configuration matrix](2026-12-16-experiment-tables-qwen35-attachment-implementation-v1/index.md)
· [Previous read-only comparison](2026-12-16-qwen35-four-attachment-precision.md)

On Q4, adding a before-state cue produced eleven closed copies of the
original function and then reached the output limit. Moving only the
instruction root ahead of the source returned the byte-identical original
file and scored 0/6. In this fixture, the prompt changes affected delivery
while leaving the original merge bugs.
[Exact source order, request bytes, and grades](2026-12-16-qwen35-q4-source-order-and-cue-implementation.json)
