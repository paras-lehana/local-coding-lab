# LFM3 retained-prefix cache and prompt batch boundaries

LFM3 Q4 returned the supplied synthetic label in two full replays and
returned UNKNOWN in two warm replays. Q6 returned the label in all
four. The new offline review verified the original request and Job
receipts, reproduced both the **43-token setup** and **89-token
follow-up** exactly using the local vocabulary, and matched all sixteen
native prompt traces. The trace separates supplied tokens, the reused
prefix, and newly evaluated tokens.

| Condition | Reused tokens | Prompt chunk starts | New tokens by chunk |
|---|---:|---|---|
| Setup, both weights | 0 | 0, 32 | 32, 11 |
| Warm, both weights | 45 | 45, 77 | 32, 12 |
| Cold, both weights | 0 | 0, 32, 64 | 32, 32, 25 |

At the original 32-token batch size, warm and cold requests evaluate
different token ranges together. Both batching and the state carried
across requests remain possible explanations.

The next native comparison keeps the original prompts, seed, one 8K
CPU slot, f16 KV, awake mode and 1.25 GiB resident ceiling. It tests both
warm and cold on Q4, Q6 and QAD at these sizes:

- **Batch and microbatch 1.** Each evaluated position is isolated into
  a one-token chunk in both arms.
- **Batch and microbatch 45.** Both arms evaluate the 44-token suffix
  together. Cold prefill evaluates the preceding 45 tokens first.
  Warm prefill reuses the prefix from the setup and its generated reply.

If Q4 still diverges with one-token chunks, a different prefill chunk
boundary alone cannot explain the result. If both new settings align
the answers, batching is implicated. Each new arm checks the planned
boundaries against the actual native log before accepting a result.

The observer is live behind the invoice-format predecessor. The entry
requires 5.25 GiB available RAM, 12 GiB available commit, 1,024 MiB free
VRAM and 12.5 GiB free disk. The running RAM stop is still 3 GiB.
The vocabulary preflight sent zero model requests.

[Exact token IDs, archived logs and registration](2026-12-14-lfm3-awake-prefix-batch-boundaries.json)
· [Original matched answers](2026-12-13-lfm3-awake-prefix-cache-matched-quants.json)
· [Configuration adoption](2026-12-14-lfm3-batch-boundaries-adoption.json)
