# Cache expiry and streaming CSV on six earlier configurations

**I would review every cache constructor and every stream parser here.**
Four cache implementations passed all 34 original checks and every
new clock and capacity test. Each also allowed a NaN lifetime and
retained an entry a million clock units later. Gemma 12B rejected
NaN but broke eviction. Its separate CSV answer was the closest on
correctness. It still lost a valid field and kept a growing input copy.

[Twelve assignments](2026-12-18-twelve-coding-tasks.md) ·
[Raw measurements](2026-12-18-cache-and-streaming.json) ·
[Ledger mapping](2026-12-18-cache-and-streaming-adoption.json) ·
[Configuration export](2026-12-18-experiment-tables-twelve-v1/index.md)

## TTL and LRU cache

This programming exercise concerns an expiring key-value store.
It tells us nothing about the inference engine's KV cache.
The prompts asked for expiration at the exact deadline, a purge of
expired entries before eviction, and recency updates on read without
extending entry lifetime.

| Configuration | Original /34 | Boundaries /5 | Translated clock traces /12 | Capacities /3 | Invalid inputs /7 | Original time |
|---|---:|---:|---:|---:|---:|---:|
| [October Flint IQ3_XXS](2026-10-23-flint-coding.json) | 34 | 5 | 12 | 3 | 6 | 225.6 s |
| [Qwen3.6 IQ3_S](2026-10-24-qwen-iq3s-cached-coding.json) | 34 | 5 | 12 | 3 | 6 | 140.4 s |
| [Qwen3.6 Q4_K_M](2026-10-24-qwen-q4-native-coding.json) | No answer | — | — | — | — | 1,052.1 s |
| [Gemma 4 26B QAT](2026-10-26-gemma-resident6-coding.json) | 34 | 5 | 12 | 3 | 2 | 691.1 s |
| [November Flint Q3_K_XL](2026-11-10-flint-native72-completion.json) | 34 | 5 | 12 | 3 | 6 | 1,235.5 s |
| [Gemma 4 12B QAT](2026-11-10-gemma12-complete-off72.json) | 4 | 5 | 0 | 0 | 5 | 115.1 s |

The seven constructor checks require ValueError on Boolean capacity,
2.0 or 1.1 as capacity, and NaN, Boolean, None or string lifetimes.
The two float capacities distinguish integral values from fractional
ones. This is an explicit strict interpretation. All five returned
programs accepted a positive fractional lifetime and expired it on
time. Four used a comparison that let NaN through. The invalid-input
view is disclosed separately from ordinary workload correctness.

**Gemma 12B** removed one key from its recency list and another
from its value store. It passed the five short cases but raised
KeyError at every larger size. A reviewer used the same popped key
for both structures. That recovered 34/34, 5/5, 12/12 and 3/3.
The constructor still accepted Boolean parameters. Only November
Flint supplied raw Python for this task.

## How much work does insertion take?

These are traced Python line events inside the candidate code for
16 inserts into a full live cache. Correctness checks cover insert,
read hits and the eviction of expired entries after recent reads.
An error has no line score. The measurement does not estimate
tokens per second, wall time or actual memory usage.

| Implementation | Capacity 32 | 128 | 512 | Purge half the keys at 512 |
|---|---:|---:|---:|---:|
| October Flint | 1,152 | 4,224 | 16,512 | 1,287 |
| Qwen3.6 IQ3 | 1,248 | 4,320 | 16,608 | 1,803 |
| Gemma 26B | 624 | 2,160 | 8,304 | 1,030 |
| November Flint | 672 | 2,208 | 8,352 | 1,032 |
| Gemma 12B | Error | Error | Error | Error |
| Reviewer repair of Gemma 12B | 720 | 2,256 | 8,400 | 1,291 |
| [Independent reviewer implementation](../benchmarks/checks/ttl_fixed_lifetime.py) | **192** | **192** | **192** | 1,545 |

Because the clock is monotonic and every key has the same lifetime,
write order also gives expiration order. The reviewer kept two
ordered dictionaries, one for expiry and one for recent reads.
The implementation can stop checking when the oldest write is
still live. It passed all workload and constructor checks. There
is a cost to maintaining two indexes. The half-expired case needed
more traced lines than Gemma 26B, and a variable TTL per key would
require a different design. No reviewer work enters model scores.

## CSV streaming

The four visible replies matched their earlier response hashes
and code selections. This comparison reused the previously executed
[chunk and long-input checks](2026-12-18-csv-retention.md) and
[combination tests](2026-12-18-csv-factorial.md). Each combination
had to work in three layouts. A positive copy observation means a
full input prefix was seen in a live local variable. A negative
sample leaves other possible memory use unresolved.

| Configuration | Original /120 | Partitions /32 | Long /8 | Mixed /120 | Endings /150 | Full prefix observed | Original time |
|---|---:|---:|---:|---:|---:|---|---:|
| October Flint | No answer | — | — | — | — | — | 760.9 s |
| Qwen3.6 IQ3 | 46 | 12 | 2 | 36 | 64 | No | 127.8 s |
| Qwen3.6 Q4 | 69 | 16 | 2 | 72 | 120 | No | 911.6 s |
| Gemma 26B | 104 | 32 | 6 | 68 | 120 | No | 2,135.2 s |
| November Flint | No answer | — | — | — | — | — | 3,002.5 s |
| Gemma 12B, reviewed block four | 120 | 32 | 8 | 118 | 145 | Yes | 1,142.9 s |

The selected fourth Gemma 12B block had the same tested counts as
its first block. The two middle blocks each passed four original
cases and no mixed or ending inputs. The selected answer omitted a
final standalone quoted empty field without a terminating newline.
The selection was preserved from the existing review. None of the
four visible replies followed the bare-code instruction.

The missing Qwen3.6 Q4 cache answer and both missing Flint CSV
answers ended at the full 16,384-token output limit. These three
requests consumed 49,152 generated tokens and about 80 minutes.
They supply evidence about delivery. There is no program to grade.

## How to audit this result

[Verifier](../scripts/verify_cache_streaming.py) ·
[Capacity fixture](../benchmarks/checks/coding-v1/ttl_capacity_growth.py) ·
[Clock fixture](../benchmarks/checks/coding-v1/ttl_translated_clock.py) ·
[Earlier clock study](2026-12-18-ttl-translated-clock.md)

The cache work ran 18 separate Python 3.12 WASI guests, including
ten runs of five archived answers, four calibration runs and four
reviewer runs. Each guest had a 128 MiB memory limit, fixed fuel,
no mounted host directories and no inherited environment or network.
All 18 closed with empty stderr. No model was loaded. The public
checks read the receipts and run local tests of the authored reference.

```powershell
python -m scripts.verify_cache_streaming
python -m scripts.compare_twelve_tasks
python -m unittest discover -s tests -p test_cache_streaming.py
```
