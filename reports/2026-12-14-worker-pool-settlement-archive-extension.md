# Worker-pool settlement across 19 archived deployments

Of **19 deployments**, **17** produced a verdict on all three
supplemental settlement checks. The 17 replies contain **16 distinct
implementations** because Dhir 2B Q4 CPU and stock repack produced
the same selected bytes. Eight distinct implementations passed
one check and eight passed zero. The two unscored programs stopped
during JavaScript loading. The earlier Flint implementation remains
the only recorded **3/3** on this fixture.

| Supplemental check | Distinct implementations passing |
|---|---:|
| Reject promptly while a peer is unresolved | 0/16 |
| Wait for a replacement worker and return ordered results | 2/16 |
| Preserve a null rejection and stop starting new work | 6/16 |

Dhir 2B Q4 CPU led the earlier frozen suite at **9/11**. It passed
only the null-rejection check here. It failed to start the replacement
worker and held the failure while a peer was pending. Qwen2.5-Coder
7B Q4 and Qwen3 4B Instruct Q6 passed the replacement-worker check.
The two JavaScript loading failures were Dhir 5B Q4 CPU and Dhir 2B Q4
no repack. They retain missing settlement scores.

The existing virtual-time fixture and four authored controls were
reused in isolated QuickJS guests. The complete authored worker passed
all three checks. All three incomplete authored variants failed their
specified behavior. Five existing canonical results were independently
reproduced and 12 additional deployment rows gained settlement scores.
The original frozen Node verdicts and process-wide unhandled-rejection
checks retain their existing records. This replay made zero model
requests.

## Working-set measurement

One trim removed **55.67 MiB** from the newly queued LFM3 observer's
reported working set. It was waiting for the live batch predecessor and
had zero child processes. Its private commit held at **45.24 MiB** and
the observer kept its exact process identity. Available RAM was
**3.48 GiB** immediately before the trim and peaked at **3.50 GiB**
in the following three seconds. Those are whole-system readings and
include concurrent Windows activity. The trim left available RAM below
LFM3's **5.25 GiB** load floor. [Windows working-set API](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-emptyworkingset)

[Exact source pins, guest receipts and trim measurements](2026-12-14-worker-pool-settlement-archive-extension.json) ·
[Canonical adoption](2026-12-14-worker-pool-settlement-archive-adoption.json) ·
[Comparison with Flint](2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)

## Deployment results

| Deployment | Original frozen suite | Supplemental settlement |
|---|---:|---:|
| Dhir 2B Q4 CPU | 9/11 | 1/3 |
| Dhir 2B Q4 GPU | 7/11 | 0/3 |
| Dhir 2B Q8 CPU | 6/11 | 1/3 |
| Dhir 5B Q4 CPU | — | Unscored |
| Dhir 2B Q4 stock repack | 9/11 | 1/3 |
| Dhir 2B Q4 no repack | — | Unscored |
| Qwen3.5 9B Q4 CPU | — | 1/3 |
| Qwen2.5-Coder 14B Q4 CPU | 6/11 | 0/3 |
| Qwen4 35B Q4 capped CPU | — | 1/3 |
| LFM2.5 1.2B Q6 CPU | 6/11 | 0/3 |
| Qwen3 8B Q4 GPU37 | — | 0/3 |
| Gemma 3 4B QAT Q4_0 GPU35 | — | 0/3 |
| Phi-4-mini Q6 CPU | 4/11 | 1/3 |
| Qwen2.5-Coder 7B Q4 GPU5 | 5/11 | 1/3 |
| Qwen3 1.7B Q6 GPU16K off | 4/11 | 1/3 |
| Qwen3 1.7B Q6 GPU16K cap 512 | — | 0/3 |
| Qwen3 4B Instruct 2507 Q6 | 4/11 | 1/3 |
| Qwen3.5 0.8B Q8 CPU | — | 0/3 |
| Qwen3.5 2B Q6 | 7/11 | 0/3 |
