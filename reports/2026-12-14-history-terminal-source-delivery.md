# Which instruction bytes reached the final history replies

All **28** completed follow-up answers received the exact bodies of
all five active files and the refreshed runtime file in the generating
API request. **27** also received the previous version of the same
runtime file. **Nine** carried the legacy policy. All 28 returned the
current runtime revision and retry limit. The requests belong to 30
archived llama.cpp and Strata runs. The audit matched each generating
request to its original streamed answer and verified every tool body.
[Exact body hashes, request receipts and typed verdicts](2026-12-14-history-terminal-source-delivery.json)
· [Opening-route audit](2026-12-14-history-root-discovery-audit.md)
· [Model checklist evidence](2026-12-14-terminal-delivery-checklist-evidence.json)

| Deployment | Final follow-up input / cached tokens | Outcome |
|---|---:|---|
| Qwen3.6 Q4, 2,048 MiB expert cache, 640 records | 52,030 / 51,977 | All five current sources, both runtime revisions and one ledger copy. Passed the whole contract in 365.38 s. |
| Gemma 4 26B QAT, 640 records | 52,231 / 52,154 | Same source inventory and exact contract pass in 631.56 s. The separate 320-record run returned 318. |
| Flash-Next IQ3_XXS, Strata, 640 records | 51,534 / 51,481 | Its last captured request retained all five sources and both runtime versions. The stream supplied no visible fact object. |
| Qwen3-Coder 30B UD-Q4, 120 records | 9,974 / 9,923 | Its final request had the refreshed file only and all five active sources. It scored 6/6 on facts and failed the first READY and read-inventory contract. |

This moves the proof from a successful read earlier in the conversation
to the exact request which generated the final. A preserved payload
and an updated fact measure different parts of the workflow. GLM and
Kimi retained the sources and selected the new runtime values while
miscounting the ledger. Flash-Next's 640-record run establishes source
delivery through its last request, with no final-answer grade. The
Qwen3-Coder-Next initial run stopped before the follow-up request.
[Earlier whole-contract and timing results](2026-12-13-archived-long-history-verification.md)

## Matched next experiment

The fastest complete root-only Qwen3.6 controls at 120, 320 and 640
records each have two pinned payloads. One preserves their original
request bytes. The other replaces only the older runtime body with a
short superseded marker. The tool call ID, path, current runtime body,
ledger, message order, sampling fields and all other encoded request
bytes are preserved. Each edit removes **46 serialized bytes**. The
comparison tests competing instructions. Native prefill speed and
cache behavior remain to be measured on the exact paired payloads.

Use the 120-record pair first on a restored, verified Qwen3.6 profile.
Run the same two arms with fresh slots before measuring a cached
follow-up. Keep the 320- and 640-record payloads faithful to their
original profiled launches. Record typed new values, retained facts,
read inventory, first visible text, cache hits and terminal status.
LFM3 retains its current native reservation. This audit submitted
zero model requests.

The archived Qwen3.6 GGUF path is absent. Restoring the pinned
20.61 GiB artifact requires **33.11 GiB** free with the lab's 12.5 GiB
reserve, before temporary transfer storage. The latest restore check
found **12.67 GiB** free. [Artifact pin](../catalog/candidate-roster-50.json)

The subsequent table-space recovery raised free space to **13.03 GiB**.
The public artifact prefix is reachable, and the restore still needs
another **20.08 GiB** with the reserve. [Latest restore preflight](2026-12-14-qwen36-restore-and-table-space.md)

## Reproduce

```powershell
python -m scripts.verify_history_terminal_delivery local-data reports/2026-12-13-archived-long-history-verification.json reports/2026-12-14-history-root-discovery-audit.json output.json --wire-sha256 c4758a0033192f9a8f19138edada0bdc711dbb561696927791b358f61af6240a --route-sha256 130b42ac0556808c1ffba89a4069afb5e7a9130a5cce4f91a73d79aa7a440b9f
```

Use `--packets-dir` with a fresh private directory to generate the paired
requests and their hash manifest.
