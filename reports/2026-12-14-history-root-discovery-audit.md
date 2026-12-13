# Root-only instruction discovery in 30 archived model runs

**28 of 30** runs read all five active fixture files before the first
final, with each path disclosed before its first successful call. All
30 opening requests exposed only `AGENTS.md` among the fixture paths.
The changed runtime file reached a subsequent captured request in
**29 runs**, including one that ended without a second final answer.
These are archived Windows and Strata responses.
[Exact per-run evidence](2026-12-14-history-root-discovery-audit.json)
· [Original facts and timing](2026-12-13-archived-long-history-verification.md)

| Deployment | Root discovery and outcome |
|---|---|
| Qwen3.6 Q4, 2,048 MiB expert cache, 640 records | Read all five active sources and the changed runtime. Correct count and 6/6 facts in 365.38 s. |
| Gemma 4 26B QAT, 320 and 640 records | Both runs read all five active sources and the changed runtime. The 320-record run counted 318. The 640-record run passed in 631.56 s. |
| GLM-4.7-Flash UD-Q4 balanced | Complete route and correct 120 count. Three separate Q4/Q5/Q6 runs also read the active files and answered 6/6 follow-up facts, but counted 242 or 243. |
| Gemma 4 31B dense QAT | Complete route, 120 records and 6/6 follow-up facts in 2,029.03 s under the extended window. |
| Qwen3-Coder-30B UD-Q4 | Read four of five active sources before the first final. It read the updated runtime on the follow-up and returned 6/6 facts. The READY format and read inventory failed. |
| Kimi Linear Q4 f16 | Found all five active files, read the legacy rule and reread the ledger. It returned 242 for the 120-record ledger, with 6/6 follow-up facts. |
| Qwen3-Coder-Next Q4 | Both attempts requested `.clude/CLAUDE.md` once. The recovery corrected the path, delivered all five active sources and passed in 1,177.59 s. The initial run stopped with four active files. |
| Strata Flash-Next IQ3_XXS | The 120-record profile passed in 219.01 s. The 640-record profile read all five active sources and put the changed runtime in the next request, then ended without a visible fact object. |

The opening request exposes a path through user or system text or a
tool definition. Later requests can expose paths through a successful
tool return from an earlier turn. Treat self-generated path text and echoed read errors as unverified. Each replay reverified its original
prompt and tool sequence from the SSE and request receipts. The runtime
refresh check also matched the updated bytes in a later request. The
archive contains **nine** first-phase reads of the legacy rule. That
read audit is independent of whether the final answer used the old rule.

This separates source discovery, source delivery, and a correct final.
The six-file test used for the current Qwen4 result named the paths
up front. Preserve the pending Continue reread's existing prompt.
In the separate root-only trial, hold source delivery fixed across
settings and record missed files, fresh prefill and final-answer
accuracy independently. [Current experiment plan](../docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md)
· [Fourteen model checklist updates](2026-12-14-file-workflow-checklist-reconciliation.json)

## Reproduce the audit

Run the verifier on an archive containing the original request, SSE,
tool and answer receipts, with the previous wire review's SHA-256.

```powershell
python -m scripts.verify_history_opening_route local-data reports/2026-12-13-archived-long-history-verification.json output.json --prior-sha256 c4758a0033192f9a8f19138edada0bdc711dbb561696927791b358f61af6240a
```

[Verifier](../scripts/verify_history_opening_route.py) · [Three path-evidence tests](../tests/test_history_opening_route.py)
