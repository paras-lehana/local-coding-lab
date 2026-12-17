# Qwen3.5 reaches the fallback index in two missing-policy worktrees

The Qwen3.5 0.8B Q6_K model received the same serialized link-cued opening
as the previous 4K unchanged arm. In both fresh Continue worktrees, it
read the script and Claude router, encountered the verified failure of
`docs/rules/current.md`, and then read the exact fallback index. Both
initial policy-error results appeared in request 4.

| Frozen worktree | What happened after the verified index read | Final result |
|---|---|---|
| Recovered | The model requested `releases/lantern-cadence.md`. The index points to the file under `docs/releases/`. The editor never delivered the replacement policy. The model repeatedly tried to read `.`. | No changed script or visible final. [Exact recovery trace](2026-12-17-qwen35-q6-lantern-link-cue-recovered-live-continue.json) |
| Omitted | The index was delivered and specified that no active policy existed. The model repeatedly requested the index again. | No `NO_CURRENT_RULE` response. The script stayed intact. [Exact omission trace](2026-12-17-qwen35-q6-lantern-link-cue-omitted-live-continue.json) |

The model received the exact `AGENTS.md` attachment in both cases and
never read `.github/copilot-instructions.md`. Each worktree made 13
successful chat requests and then three requests without the original user
message, all rejected by the native template. The successful request
windows were 43.31 and 43.39 seconds. Both isolated Jobs closed cleanly and
the monitored Windows event snapshots matched. Neither case reached the
preconditions for grading a saved implementation.

The cue yielded a valid fallback-index read. The recovered worktree also
shows that following a link in the index requires a second correct path
resolution. The omission worktree shows a separate stopping failure after
the decisive evidence was already available. [Unchanged worktree and 8K comparison](2026-12-17-qwen35-q6-lantern-live-continue.md) ·
[Ledger adoption](2026-12-17-qwen35-q6-lantern-cued-recovery-omission-adoption.json)
