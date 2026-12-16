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

For the API comparison, use the collector against a separately owned and
admitted llama.cpp server. It verifies the actual model alias and 16K slot.
It begins with the root prompt, allows only bounded reads and the three
permitted saves, and sends the revised prompt in the same conversation.
Each phase has a whole-prompt deadline. Use a new attempt directory for
each effort and keep the frozen comparison separate from extended runs.
For a time-limited native server reservation, set `--total-deadline` to the
available collection time in seconds, leaving time for startup and shutdown.
Both phases and the readiness probes share that budget. A stopped second
phase records `total-deadline` and preserves the first phase for separate
source and code review. A partial run has no combined verdict.
Server supervisors that call the collector in-process can pass their stop
event to `run`. If the supervisor stops the server while a request is waiting,
the collector closes the active phase worker and records `cancelled`.
Previously finished phases retain their own evidence.

```powershell
python -m scripts.collect_sync_planner_candidate --endpoint http://127.0.0.1:8081/v1 --model OWNED_MODEL_ALIAS --output local-data/sync-a-high --slot-tokens 16384 --max-tokens 2048 --effort high --reasoning-budget 512
python -m scripts.review_sync_planner_sources --collection local-data/sync-a-high/phase-1 --output local-data/sync-a-high/source-phase-1.json
python -m scripts.review_sync_planner_sources --collection local-data/sync-a-high/phase-2 --output local-data/sync-a-high/source-phase-2.json
```

The collector records the exact chat requests and streams. For each request
it checks the rendered tool-return strings, counts native tokens, reserves
the requested output budget plus 128 tokens, and checks the returned input
count. It stores a separate snapshot of the candidate files for each phase.
The source reviewer rechecks each bound request, tool call and terminal
stream before using the captured ranges. The API lane saves candidate code
for isolated grading. Live editor evidence comes from a separate run.

Preserve phase one's terminal reply, trace and saved source files before
advancing in a manual editor run. Replace the two pinned documents, then
send phase two in the same conversation. The replacement preserves the
candidate's existing code.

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
no runnable tests. The Linux sandbox mounts those four exact files, preserving
the fixture's `src/` and `tests/` layout. Both package and legacy flat imports
resolve to the saved sources. Unittest cases and plain zero-argument test
functions can receive results. An empty test suite or unsupported framework
dependency remains visible separately from the frozen behavior groups.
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
