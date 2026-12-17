# Same cache, different clocks

**All 20 archived replies had passed the original 34 cache checks.**
Fourteen of their 15 different implementations behaved correctly in
all 12 new traces. Qwen4 Q4 lost data at two integer boundaries.
Its answer also had the strongest input validation. None of these
implementations combined both protections.

For code review, keep exact integers when calculating expiry and
write explicit tests for invalid inputs. A passing example with a
small clock can hide an error that appears with nanosecond timestamps.
This result concerns one cache task selected for earlier success.
It cannot establish a best coding model or the effect of a quant.

## What changed the result

The same operations should produce the same reads when we shift the
clock and multiply both elapsed time and lifetime by a positive factor.
We tested a capacity of three and a lifetime of three time units.
Our independent list implementation used small integer ticks throughout.

| Starting clock | Unit | Requests passing all three traces | Qwen4 high/512 |
|---|---:|---:|---|
| 0 | 1 | 20/20 | All pass |
| −32 | 0.25 | 20/20 | All pass |
| 10¹⁸ | 1 | 19/20 | Immediate miss on the first read |
| −2⁵³ | 2⁵³ + 1 | 19/20 | Live key missing at tick 3 |

Qwen4 converted the lifetime to a float. At 10¹⁸, adding 3.0 can round
back to the original timestamp. An entry storing Python `None`
immediately appeared absent. A separate miss marker made that observable.

The second failure is subtler. The first entry expires exactly at tick 3.
Its most recent read had made it the most recently used entry. A rounded
deadline kept it alive during insertion, which displaced the live peer
written at tick 1. The subsequent read of that peer missed a tick early.
A [small independent implementation](../tests/test_ttl_translated_clock.py)
reproduces both first mismatches by converting only the lifetime to float.
The exact-integer version passes all 12 traces. The return values are
direct observations. The eviction explanation comes from analysis of
the arithmetic and this reproduction.

Each trace has a shared 12-operation opening followed by 180 mixed
operations. The two failures occur at zero-based steps 1 and 6, before
the three input seeds diverge. **Six failed traces represent two
repeated examples.** We did not sample three answers from any model.

## Per-configuration results

**Traces** are the 12 new sequences. **Clock** repeats the five
[earlier boundary cases](2026-12-14-ttl-clock-boundaries.md).
The last two columns show what the constructor did with `True` as
capacity and a NaN lifetime. “Retained” means a stored value was still
returned at the late read. Rejection is the defensive behavior we
looked for in these extra probes. The original scoring rules stay fixed.
Source IDs are short prefixes of SHA-256 digests. Same source means
the same selected Python bytes, even when transport or timing differed.

| Model | Original configuration | Source | Traces | Clock | True | NaN |
|---|---|---|---:|---:|---|---|
| [Qwen3.5-4B](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | Q6 GPU33 full coding | 88556fef | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3.5-4B](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | Q6 GPU33 qualification | 88556fef | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3.5-9B](../docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | Q4 common coding | b4bb1a5b | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3.5-9B](../docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | Q4 CPU16K cap 1024 | ef0b4887 | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3.5-9B](../docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | Q4 CPU16K cap 512 | 30338fb8 | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3-8B](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | Q4 CPU16K thinking off | efbca5ca | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3-8B](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | Q4 GPU37 native thinking | d63ce5ef | 12/12 | 5/5 | Accepted | Retained |
| [Qwen3-8B](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | Q6 GPU28 native thinking | 483d7354 | 12/12 | 5/5 | Accepted | Accepted, miss |
| [Qwen4-35B-A3B](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | Q4 experts4 high/512 | 345117dd | 6/12 | 3/5 | Rejected | Rejected |
| [Bonsai 2.5 27B](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | PTQ1_0 GPU30 | 6a56bfc5 | 12/12 | 5/5 | Rejected | Retained |
| [Dory 4B](../docs/tasks/2026-12-07-dory-4b/dory-4b-q5.md) | Q5 CPU cap 256 | f3d9519a | 12/12 | 5/5 | Rejected | Retained |
| [K2 MoVA 36B](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | IQ2 CPU high/512 | 24f044ee | 12/12 | 5/5 | Accepted | Retained |
| [Bolt 74B](../docs/model-research/2026-12-11/nemotron-bolt-74b.md) | Official CPU QAD thinking off | ab275aab | 12/12 | 5/5 | Rejected | Retained |
| [Flint 1.1 intact](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | IQ2 CPU 4K, 2.5 GiB cap | 89dcb9b8 | 12/12 | 5/5 | Accepted | Retained |
| [Flint 1.1 intact](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | IQ2 CPU 4K, 3.5 GiB cap | 89dcb9b8 | 12/12 | 5/5 | Accepted | Retained |
| [Inkling-2-Mini](../docs/model-research/2026-12-02/inkling.md) | Compact32 CPU2K cap128 | e4b35146 | 12/12 | 5/5 | Accepted | Retained |
| [Bonsai 2.5 27B](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | PTQ1 CPU 4K, MTP, 2.75 GiB | 2c2b16eb | 12/12 | 5/5 | Accepted | Retained |
| [Bonsai 2.5 27B](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | PTQ1 CPU 4K, plain, 2.75 GiB | 2c2b16eb | 12/12 | 5/5 | Accepted | Retained |
| [Bonsai 2.5 27B](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | PTQ1 CPU 4K, plain, 3.5 GiB | 2c2b16eb | 12/12 | 5/5 | Accepted | Retained |
| [Bonsai 2.5 27B](../docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | PTQ1 CPU 4K, MTP, 3.5 GiB | 2c2b16eb | 12/12 | 5/5 | Accepted | Retained |

- **Qwen4** was the only answer to reject NaN. It also rejected
  Boolean capacity, as did Dory, Bolt and the GPU30 Bonsai answer.
  Across 20 replies, 16 accepted Boolean capacity and 19 accepted
  NaN. Eighteen retained the NaN entry. Qwen3-8B Q6 accepted it
  and later returned a miss. All rejected capacity `2.0` and handled
  the exact fractional expiry.
- **Inkling-2-Mini** completed the [2K Compact32 code case](2026-12-17-inkling32-cpu2k-frozen-ttl-cap128.md)
  in 364.17 seconds. Its portable 4/34 result falls outside this selection.
  Its [interrupted 4K request](2026-12-18-inkling32-whea124-stop.md)
  was a different experiment with no answer.
- **Bonsai** produced identical CPU code across [four extended runs](2026-12-17-bonsai-ws35-one-proposal.md).
  One MTP proposal at 2.75 GiB took 26m 26s, the shortest of the
  four. The 3.5 GiB plain run beat 2.75 GiB plain by 6m 15s.
  All four fall outside the 20-minute comparison. The GPU30 answer
  differs in more than hardware, so its stricter check cannot be
  attributed to the GPU.
- **Dory** was the only whole, unfenced Python reply among these
  20. The other checks use the unchanged selected code blocks.
  Correct behavior and direct usability are separate metrics.

## How to check this result

1. We matched the 15 qualifying requests in the [December 13 archive](2026-12-13-archived-ttl-cache.json)
   and five subsequent direct reports to every 34/34 cache result
   in the preceding ledger. The initial group had 18 requests.
   Two later matches at 3.5 GiB linked to the identical Bonsai
   implementation after execution. The source set remained at 15.
2. After reviewing earlier answers, we fixed a [supplemental test](../benchmarks/checks/coding-v1/ttl_translated_clock.py)
   with data seeds 73, 74 and 75. It compares every read by value
   and type, including false, zero, empty strings, Hindi keys, composed
   and decomposed Unicode. Complete traces made 97, 94 and 94 reads
   respectively. A mismatch stops that trace. We also repeated
   [constructor checks](2026-12-16-ttl-constructors-across-archive.json).
3. We ran 15 distinct implementations and three authored controls in
   fresh WASI guests, separately. The reference passed 12/12, a
   floating-clock control 6/12 and a control that checked only the
   oldest entry for expiry 0/12. No guest had a directory mount,
   inherited environment, network or threads. Limits were 128 MiB
   of guest memory, 3.9 billion fuel units and eight seconds inside
   the guest. All 18 exited successfully. No monitored event was added.
4. Run `python scripts/verify_ttl_translated_clock.py` and
   `python -m unittest discover -s tests -p "test_ttl_translated_clock.py"`
   at the repository root. These check hashes, prior verdicts, matched
   reports, trace results and authored reproductions. They do not run
   private model code. Raw answers remain local. This was a targeted
   diagnostic chosen after seeing earlier boundary failures.

The [evidence](2026-12-18-ttl-translated-clock.json) and
[selection record](2026-12-18-ttl-translated-clock-adoption.json) add 20
diagnostic rows and preserve 2,987 earlier attempt seals. The [tables](2026-12-18-experiment-tables-ttl-translated-clock-v1/index.md)
now cover 3,007 records and 2,419 configurations. Five new columns show
each clock scale and the combined result. Untested cells stay untested.
There were zero new model requests. No production recommendation changed.
