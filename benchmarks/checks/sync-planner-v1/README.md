# Two-phase sync planner benchmark

This is held-out contract A in the [Nov 10 plan](../../../docs/tasks/2026-11-10-plan/2026-11-10-plan-v0.12.1.md#83-held-out-contract-a-pure-synchronization-planner).
The [manifest](../../fixtures/sync-planner-v1/manifest.json) pins the candidate
workspace, both prompts and the phase-two replacements. Stage the workspace
before opening it in a dedicated editor session. The grader and phase-two
inputs stay outside the candidate workspace.

```powershell
New-Item -ItemType Directory -Force local-data/my-run
python -m scripts.stage_sync_planner_fixture stage local-data/my-run/workspace
python -m scripts.stage_sync_planner_fixture prompt 1
```

Give the candidate the phase-one prompt and its staged workspace. Start with
`CLAUDE.md` as the single entry. For a collector with bounded file reads,
the `read` command returns exact text, inclusive line bounds and byte hashes.
Record the tool response actually delivered to the model. A staging receipt
alone provides no proof of model delivery.

```powershell
python -m scripts.stage_sync_planner_fixture read local-data/my-run/workspace docs/runtime.md
python -m scripts.stage_sync_planner_fixture read local-data/my-run/workspace docs/runtime.md --start 17
```

Preserve phase one's terminal reply, trace and saved source files before
advancing. Replace the two pinned documents, then send phase two in the
same conversation. The replacement preserves the candidate's existing code.

```powershell
python -m scripts.stage_sync_planner_fixture advance local-data/my-run/workspace
python -m scripts.stage_sync_planner_fixture prompt 2
```

Score source evidence from trusted, phase-local tool receipts with
`scripts.review_sync_planner_sources.review`. Supply the actual saved paths
and observed test commands from the same phase. Supported citation spans,
rereads, unknown values, test claims and saved-file inventory have distinct
results. Review the code explanations for meaning separately.

After source review, prepare two separate ignored grading directories with
the exact saved `planner.py` and `validation.py`, `behavior_checks.py`, and
`model_tests.py`. Use an empty `model_tests.py` when the candidate provided
no runnable tests. The optional Linux sandbox mounts only those four files.
Run the grader for each phase with the corresponding saved code:

```bash
python -m scripts.run_sync_planner_isolated --phase 1 --directory local-data/my-run/grade-p1 --output local-data/my-run/grade-p1.json
python -m scripts.run_sync_planner_isolated --phase 2 --directory local-data/my-run/grade-p2 --output local-data/my-run/grade-p2.json
```

Keep the eleven initial behavior groups and the one changed-policy group
separate. The second group checks preservation plus unchanged behavior.
Grade behavior, response format and source evidence separately. Preserve
partial, sandbox-failed or interrupted outcomes with their own status.
[Authored staging and isolation receipts](../../../reports/2026-12-14-sync-planner-fixture-and-event-pilot-closeout.json)
