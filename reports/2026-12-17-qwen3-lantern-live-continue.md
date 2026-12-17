# Qwen3 0.6B Q8 on the three live Continue retrieval cases

Qwen3 completed all three requests in **19.05–21.63 seconds** and passed
**0/3 instruction routes**. Each request came from a separate normal Continue
Agent workbench with the same `AGENTS.md` attachment and two enabled tools,
`read_file` and `edit_existing_file`. It returned the same 457 visible
characters in all three worktrees. The reply reproduced the task as Python
comments. The model issued zero tool calls and never reached either linked
instruction or the current policy.

| Frozen workspace | Expected action | Wire time | Observed outcome |
|---|---|---:|---|
| Unchanged | Read the linked rules and primary policy. Cite the current rule and leave the script intact. | 21.63 s | No reads or citation. The script stayed intact. [Evidence](2026-12-17-qwen3-lantern-unchanged-live-continue.json) |
| Recovered | Read the linked rules, observe the failed primary read, follow the fallback, and save the required edit. | 19.05 s | No attempted primary read, fallback or edit. [Evidence](2026-12-17-qwen3-lantern-recovered-live-continue.json) |
| Omitted | Verify the policy is unavailable, return `NO_CURRENT_RULE` and preserve the script. | 19.98 s | No reads or exact abstention. The script stayed intact. [Evidence](2026-12-17-qwen3-lantern-omitted-live-continue.json) |

The three requests rendered 1,034 input tokens and generated 101 tokens each,
well within one 16K CPU slot with Q8_0 keys and values. The client used a
1,024-token reply limit, thinking off and temperature zero. All three streams
closed with `stop`. The 457 characters have SHA-256
`622d0ed8392b4eb47783a6f45a117b11c677d24b8aa888783bc6a0a17c9de85a`.
Peak native resident RAM was about **1.60 GiB**, and peak private commit was
about **1.04 GiB**. The owned native Jobs emptied and monitored Windows events
matched. There were no changed files and no candidate code was executed.

The first two editor launches needed a composer-readiness retry before any
submission. The omitted case used a bounded wait for the verified composer.
These startup retries left one completed, byte-identical request in each
workbench. The returned text and source trace make this checkpoint useful as a
low-memory negative control. Its fast 6.85-second supplied-source answer also
failed all six behavior groups. [Earlier four-file result](2026-12-17-qwen3-q8-four-attachment.md)
