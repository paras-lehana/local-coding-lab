# Guarded-server collection adapter

`scripts/collect_indic_v1.py` sends each question through the existing
`experiments/flint/collect_coding.py --worker` streamed client. It reads only
`cases.json`; neither expected answers nor the rubric enter requests. It does
not start, stop, update or configure a model server, and performs no grading or
generated-code execution. The campaign coordinator must own the guarded server,
memory/event monitoring and final cancellation/stop receipts.

Example after that server is ready with the exact selected alias on loopback8081:

```powershell
python scripts/collect_indic_v1.py --model EXACT-SERVED-ALIAS --output local-data/FRESH-RUN/indic
```

Defaults are `--endpoint http://127.0.0.1:8081/v1 --temperature 0 --seed 73
--max-tokens 1024 --deadline 600`. This explicit collector manifest supersedes
the fixture README's earlier suggested512/1200 recipe for this collection; the
questions and rubric are unchanged. Alternate allowed controls must be declared
and remain a separate diagnostic arm. The endpoint must remain loopback port8081;
HTTP proxies, redirects and credentials are rejected/disabled. It expects the
already-qualified OpenAI chat endpoint/template, not raw untemplated completion.

The output directory must not exist. Before **each** question the collector
checks `/health` ready status and the exact alias in `/v1/models`, preserving
the observations. One user message is sent without prior questions or answers,
with `cache_prompt=false`. This requests a cold prefix, not cold OS file caches
or proof the engine discarded every internal cache; record effective server
behavior separately. Sampling controls are explicit in each saved payload.

The outer deadline bounds the owned streamed-worker process from launch through
completion; a timed-out worker is killed by its process handle only. The existing
worker launches no child processes. Health/alias checks precede that request timer
and have5second socket timeouts each; total elapsed including preflight is also
recorded. The collector never kills the inference server. Root must verify request
cancellation/server liveness after any stop, rather than starting another request.

Stop at the first timeout, transport/health/alias error, length-limited output,
empty answer, tool-only answer or missing final finish marker. Save partial
evidence and keep remaining IDs in `not_run`. Only a successful worker with
nonempty final content, finish `stop` and no tool calls is marked complete.
Completion does not imply valid JSON or correct facts. Reasoning is preserved
in the worker response/events but never substituted for the final answer.

Artifacts: `collect.json` with identities, settings, hashes and timing;
`requests/*.json` with exact worker specifications/payloads;
`requests/*.events.jsonl` with parsed SSE events, not raw TCP bytes;
`requests/*.worker.log`; untouched `responses/*.json` from the worker;
`preflight/*.json`; and `answers.json` compatible with the offline Indic grader.
An exception before the worker writes its response can leave no response JSON;
the event log/worker log and error receipt remain the evidence. Do not fabricate
a successful raw response. Collector reruns require a fresh directory.

Offline validation uses only saved synthetic response objects and payload/schema
checks, with no network listener, real/mocked worker execution or inference:

```powershell
python -m unittest discover -s tests -p test_indic_collector.py
```

These tests verify the adapter contract, not live endpoint behavior or server
cancellation. Actual collection and cancellation remain explicit campaign checks.
