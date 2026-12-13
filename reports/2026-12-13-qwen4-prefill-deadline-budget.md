# How much fresh context can Qwen4 read in one turn?

The cold Qwen4 Q4 CPU run on the RTX 3080 workstation processed **12,267
new tokens in 1,070.45 s**, or **11.46 tok/s**. The whole request took
**1,161.26 s** and passed 7/7 facts and 6/6 citations. Prefill was **92.2%**
of that time. The first visible text arrived at **1,099.41 s**. Holding
prefill and the 180 generated tokens fixed, doubling decode speed would
save about **45.18 s**. This calculation does not predict any engine's
performance. [Original native capture](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

## Required rates for the next tests

Use the existing 1,200-second comparison deadline. For planning, reserve
300 seconds for reasoning, visible output, file-tool round trips and
overhead. This is an illustrative planning allowance. Longer diagnostic
coding runs still keep their own declared deadlines.

| Actual input target | Required cold prefill rate with 900 s available | Minimum prefix reuse at the measured 11.46 tok/s |
|---:|---:|---:|
| 12,267 | 13.63 tok/s | 1,954 tokens (15.9%) |
| 16,384 | 18.20 tok/s | 6,071 tokens (37.1%) |
| 32,768 | 36.41 tok/s | 22,455 tokens (68.5%) |
| 65,536 | 72.82 tok/s | 55,223 tokens (84.3%) |
| 131,072 | 145.64 tok/s | 120,759 tokens (92.1%) |

The rate is actual input divided by 900 seconds. The reuse column
subtracts the 10,313 new tokens that fit in 900 seconds at the one
measured rate. It is optimistic because cache restore and prompt
evaluation overhead can grow with length. Actual input targets need
a slot with room left for generation. For a tool workflow, budget the
sum of newly processed tokens and restore costs across its requests.
An unchanged repeat, middle edit and cold process can differ by orders
of magnitude at the same configured context length.

In the existing 6,236-token changed-source trial, four checkpoints at
1,024-token spacing reused **3,009** tokens and prefilled in **449.45 s**.
Four at 8,192 spacing reused **13** and prefilled in **783.58 s**. Both
strict answers passed. The separate historical Qwen3.6 Q4 deployment
with a 2,048 MiB expert cache passed the 640-record two-turn contract at
**52,030** peak input tokens in **365.38 s**. Its GPU/CPU placement,
workload and runtime differ from the Qwen4 CPU trial. It gives us a
real long-history reference to repeat. [Prefix timing](2026-12-13-checkpoint-common-prefix-recovery-review.json)
· [Long-history archive](2026-12-13-archived-long-history-verification.md)

## Run order on this PC

1. Reuse the queued exact Qwen4 12,267-token control. Preserve the
   four-checkpoint 1,024-spacing arm, zero-checkpoint arm, changed
   middle rule and omission verdict. Compare first visible and total
   time after confirming exact facts, citations and current source.
2. Execute the existing 13-arm CPU batch/thread screen at 1,040 input
   tokens. Advance the winning arm and baseline to 6,236 tokens and
   then the identical 12,267-token request. Vary logical batch size and
   physical microbatch size independently. The article's 740 tok/s
   anecdote does not identify which flag changed or establish a rate
   for this profile. Larger physical batches can increase temporary
   buffer requirements. [Pinned screen](2026-12-10-qwen4-prefill-microbatch-thread-preflight.json)
   · [llama.cpp flag reference](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
3. After GPU qualification, hold weights, n-gram file, prompts and
   KV placement fixed. Compare official llama.cpp cache off, official
   with a bounded expert cache and Tandem at that same cache budget.
   Record batch settings, actual expert misses, disk reads, fresh and
   cached prompt tokens, first visible response and completed correct
   output. Then qualify 32K and 64K occupied input before 128K.
4. Run the saved edit and current-rule reread in Continue and Copilot.
   Inspect the actual tool schemas and source bytes passed to the
   model. Keep the older rule available as a contradiction and test
   the case where the current file is missing. Use a held-out fixture
   before promoting any context or effort profile.

The source calculations use the cold capture and its native prompt and
decode counters. This is an archive-derived planning check with zero new
inference requests.
