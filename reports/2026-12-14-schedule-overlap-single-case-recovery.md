# Single-case recovery for two archived schedulers

Both replies from the original combined-guest fuel stops now have a
clean result for each of the five bounded cases. The model code,
fixture and 12,000-line ceiling stayed the same. Each case ran in a
fresh WASI guest. Earlier combined-guest exits are preserved separately.

| Deployment | Correct returned profits | Inputs preserved | 512 adjacent | 512 overlapping |
|---|---:|---:|---|---|
| Phi-4-mini Q6 CPU | 3/3 observed | 0/5 | Line cap | Line cap |
| Qwen3.5 2B Q6 GPU25 | 1/3 observed | 0/5 | Line cap | Line cap |

**Phi-4-mini** returned the right maximum for both small unsorted cases
and the 64-job overlap. **Qwen3.5 2B** returned 20 instead of 31 on the
first small case. Its other small case also undercounted. The result for
64 fully overlapping jobs was correct. Both altered the caller's list
before either of their large cases stopped at 12,001 observed line
events. These four large cases carry an unset profit verdict.

The first recovery window closed before launch. A later window admitted
the two authored controls and three Phi cases. The last window resumed
the remaining seven fixture cases. It verified the three existing stdout
hashes before reusing those verdicts. All ten individual candidate
guests exited normally. [Exact results and controls](2026-12-14-schedule-overlap-single-case-recovery.json)
· [Earlier combined exits](2026-12-14-schedule-overlap-cohort.md)

The full supplement now has results for 17 archived replies. Qwen4 Q4
and original Flint remain the only complete five-case passes. The
frozen scores and original request settings are preserved.
[Current table](2026-12-14-experiment-tables-schedule-recovery-v1/index.md) · [Adoption receipt](2026-12-14-schedule-overlap-recovery-matrix-adoption.json)
