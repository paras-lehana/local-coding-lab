# Qwen3 0.6B Q4 with an explicit Python source instruction

Appending one explicit source-only instruction did not fix the Qwen3 0.6B
Q4 reply. It opened a Python fence, repeated its revision/status rejection
four times and reached 1,024 output tokens without completing the function.
The original wording reached the same cap with a different unfinished
implementation. Both remain unscored for behavior.
[Verified request, stream, memory and cleanup](2026-12-15-qwen3-q4-event-direct-source.json)

| Prompt | Input tokens | Output tokens | First visible | Wall time | Finish |
|---|---:|---:|---:|---:|---|
| Frozen task | 341 | 1,024 | 1.89 s | 50.26 s | Output cap |
| Frozen task plus direct-source instruction | 367 | 1,024 | 1.92 s | 43.72 s | Output cap |

The CPU runtime, arguments, sampler, 90-second case deadline and output
cap were identical. The 0.75 GiB working-set cap was active, with a
0.568 GiB sampled peak on the completed transport. Native decode was
24.47 tok/s on that run and 21.15 tok/s on the original. The same
failure to deliver code remained at the higher observed decode rate.
[Original matched Q4 and Q8 run](2026-12-15-qwen3-event-q4-q8-matched-b13016.md)

The first attempt reached server readiness, then stopped because the
payload checker ran before the collector appended the expected template
arguments. It sent no generation request. The corrected attempt used a
fresh Job and verified the rendered prompt and native token count before
dispatch. Both Jobs closed empty with identical preflight and postflight
Windows event records.
