# Four recovered TypeScript pagination comparisons

Four older isolated runs used the same frozen user message and TypeScript
5.9.3 as the earlier 18-run comparison. Each original request and reply is
linked to its published grading evidence. For Qwen3 8B, Qwen3 14B, and
DeepSeek, the published record pins an intermediate grading receipt. That
receipt pins the isolated outcome. Gemma's report pins the outcome directly.
[Receipt chains and individual checks](2026-12-13-typescript-older-receipt-recovery.json) · [Earlier 18 deployments](2026-12-13-archived-typescript-pagination-comparison.md)

| Model and serving profile | Strict compiler | Valid inputs | Invalid inputs rejected as required | Total | Original request time |
|---|---|---:|---:|---:|---:|
| [Qwen3 14B IQ3_XXS, CPU, 1.5 GiB resident cap](2026-12-11-qwen3-14b-iq3-1p5-ts-isolated.json) | TS2345 | 1/4 | 18/19 | **20/26** | 976.703 s |
| [DeepSeek R1 Distill Qwen 14B Q4, CPU, cap 256](2026-12-10-three-model-isolated-coding-grades.json) | Pass | 4/4 | 0/19 | **6/26** | 610.484 s |
| [Gemma 3 4B QAT Q4_0, GPU35](2026-12-05-gemma3-4b-qat-gpu35-cpukv-ts-validation.json) | TS2322, TS2339 | 3/4 | 0/19 | **4/26** | 15.610 s |
| [Qwen3 8B Q4, GPU37](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) | TS2322, TS2339 | 2/4 | 0/19 | **3/26** | 4.547 s |

All four raw replies used a fence. All passed the input-immutability
check and failed the `pageSize` limit. The checker permits emission after
compiler errors, which preserves the distinction between a working
runtime branch and code that a strict TypeScript build will accept.

- **Qwen3 14B** passed the trimmed decimal-string example. It failed both
  default cases and the maximum safe integer example. For the unsafe
  integer string it reported only the page-size error. Its higher check
  total mainly reflects rejecting invalid inputs. The original request
  took just over 16 minutes.
- **DeepSeek 14B** passed all four normal input examples and strict
  compilation. It failed every paired invalid-input error check. The
  original request recorded an activated reasoning boundary before its
  completed final, under the requested 256-token cap.
- **Gemma 4B QAT** passed both default cases and the maximum safe integer.
  It failed the valid trimmed string. Its selected code assigned unknown
  properties directly and placed the string branch behind a numeric guard.
- **Qwen3 8B** accepted the trimmed string and the maximum safe integer.
  Both defaults failed. Its fast reply still requires changes to the
  strict types and the invalid-input behavior before use in a codebase.

The four new receipts bring coverage of this prompt to **22 deployments**.
Qwen4 high Q4 remains the only 26/26 result and still fails the source-only
requirement. These timings reflect different serving profiles. This task
measures a single input-validation contract. Live editor and multi-file
results remain in their own benchmark records.
[Current configuration table](2026-12-13-experiment-tables-typescript-v2/index.md)
