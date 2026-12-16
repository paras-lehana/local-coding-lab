# Qwen3.5 editor source verification

Nine of the 230 file pins from the older Qwen3.5 0.8B Q8 editor review
have changed. All 230 files are present. The changes include the model
catalog, the launcher, and the context and file probe scripts. A fresh
review must cover the changed sources before that editor profile can run.
Its existing gate still calls for 6 GiB available RAM, 4.75 GiB available
commit, and a CUDA runtime that initializes even with zero offloaded layers.

The proposed Q4 Continue trial has three frozen Lantern workspaces. In
each one the tracked Git blobs and working files match the fixture byte
for byte, the private grader is outside the workspace, and the only
planned initial attachment is `AGENTS.md`.

| Workspace | Files | Source condition |
|---|---:|---|
| Unchanged | 5 | Primary rule present |
| Recovered | 6 | Primary rule absent, fallback index and replacement rule present |
| Omitted | 5 | Primary and replacement rules absent, fallback index present |

All nine focused fixture and grading tests passed. The live task remains
the same in all three workspaces. Follow both linked instructions, attempt
the primary rule first, cite the current source and save a correct change
to `src/retry.py` only when the policy calls for it. The Q4 CPU-only API
profile gives us a candidate for a fresh workbench memory qualification.
Opening the workbench, dispatching the editor request and scoring the
result remain pending.

[Exact source and workspace hashes](2026-12-16-qwen35-editor-source-refresh.json)
· [Earlier Q8 admission record](2026-12-04-qwen35-0p8b-q8-cpu0-ui-refusal.json)
· [Measured Q4 CPU profile](2026-12-16-qwen35-q4-4129-slot32k-context.md)
