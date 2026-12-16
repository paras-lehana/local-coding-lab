# Bonsai extended decoding comparison in progress

On the frozen TTL/LRU task, one-proposal MTP took 8.34 seconds longer to
show its first token than plain decoding. By 128 tokens the MTP run was
127.77 seconds ahead and had produced the same visible bytes through
that point. This is a matched prefix comparison. The plain arm is still
running and owes a complete answer and isolated behavior grade.

| Visible boundary | Plain | One MTP proposal | Exact visible bytes match |
|---|---:|---:|---:|
| 1 token | 115.23 s | 123.58 s | Yes |
| 32 tokens | 202.89 s | 180.16 s | Yes |
| 64 tokens | 292.11 s | 236.44 s | Yes |
| 128 tokens | 480.41 s | 352.64 s | Yes |

The two launch plans changed only the argument vector for drafting,
the arm name and the draft file identity. Both used the same runtime,
PTQ1_0 target, exact rendered 164-token input, 4K context, 1,536-token
reply allowance, 3,600-second request limit and 2.75 GiB resident
ceiling. The prior one-proposal answer passed 34/34 frozen checks.
The plain run used an owned Windows Job and a loopback listener. The
verified observer will capture the terminal run before source review
and isolated grading.
[Completed MTP baseline](2026-12-17-bonsai-extended-frozen-ttl-lru.md) ·
[Both launch profiles](2026-12-17-after-inkling-linked-controls-registration.md) ·
[Exact live prefix evidence](2026-12-17-bonsai-extended-plain-prefix-observation.json)

The first three boundaries preceded the Strata source checkout. That
local file copy overlapped the plain stream near 03:50 IST and is part
of the environment for the 128-token timing. Use the byte comparisons
and treat the wall-time differences as observations under apps-open
conditions.

## RAM and next native probe

A Windows snapshot during plain decoding reported 4.88 GiB available
physical RAM and 10.68 GiB available commit. The 4.84 GiB standby cache
was already included in available RAM. Ollama reported zero loaded
models. The active Bonsai server held about 2.75 GiB resident and
0.57 GiB private. There was no idle model weight allocation to clear,
and the owner apps stayed open.

The Strata telemetry source is staged in a separate SM86 worktree at
commit `4f07a6b1821ddb9f367ed113d68341d7761b1ceb`. The borrowing patch
recreated the prior build's exact runner source before the diagnostic
patch was applied. The new patch changes only the log before the
expert-pool allocation. `git diff --check` passed. The old binary and
evidence stay available for the controlled comparison. The new build
observer waits for the Bonsai reviewed result, then checks that no
engine, compiler or grader owns the machine. Entry requires 3 GiB
available RAM, 12 GiB available commit and the existing E: reserve with
space for compiler outputs. The native build and GPU probe are pending.

The GPU observer waits for the verified compiler exit. Its four-token
request keeps the previous prompt, model, borrowing mode and placement
settings. Only the binary path changes. It requires 8 GiB available
RAM, 11 GiB available commit and 6,144 MiB free VRAM before launching.
The unchanged admission and hardware event checks cover this probe.

| Registration | SHA-256 |
|---|---|
| Build | `072298c14891ee59098c37e5e7087a6195f3871fa7a47f85ab8239e644c46321` |
| GPU probe | `f4b399e1edc0bcb35805bc4080ffb75d0ab9b14b08bd093aea6a0f53f1c3fc4f` |

[Prior allocation failure](2026-12-17-strata-inkling-borrow-expert-allocation-stop.md) ·
[Telemetry and patched source](../experiments/strata/inkling-gguf-section1-borrow.md)
