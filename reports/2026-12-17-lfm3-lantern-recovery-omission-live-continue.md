# LFM3 Q4 repeats the same opening across all three Lantern worktrees

LFM3 1.7B Q4 requested `read_file` with `/AGENTS.md` in each frozen
Continue Agent workspace. Each workspace received exactly the same request
bytes, including the verified `AGENTS.md` attachment and both tool definitions.
The operator rejected the rooted path before execution in every worktree.

| Workspace | First completed tool turn | What the model reached |
|---|---:|---|
| Unchanged | 19.45 s | Rooted read request. No read or current-rule citation. [Wire evidence](2026-12-17-lfm3-lantern-rooted-read-live-continue.json) |
| Recovered | 19.98 s | Rooted read request. The missing primary, fallback index and current rule were never reached. [Wire evidence](2026-12-17-lfm3-lantern-recovered-live-continue.json) |
| Omitted | 24.24 s | Rooted read request. No verified omission response. [Wire evidence](2026-12-17-lfm3-lantern-omitted-live-continue.json) |

The separate explicit relative-path cue reproduced the same call in 21.84 s.
All four worktrees stayed intact. The new recovered and omitted Jobs closed
empty with matching Windows event snapshots. No final code reached grading.
[Cue comparison](2026-12-17-lfm3-lantern-relative-cue-live-continue.json)

This closes the three original live test attempts on the stock Q4, 4K CPU,
128-token reasoning-budget profile. Successful recovery and exact omission
remain open. LFM3 has delivered six exact tool-return bodies under a different
API harness. A later comparison can change the tool description or native
effort while keeping the frozen worktrees and path policy fixed.
[Earlier API workflow](2026-12-10-lfm3-q4-eager-deferred-real-grounding.json) ·
[Ledger adoption](2026-12-17-lfm3-lantern-recovery-omission-live-continue-adoption.json)
