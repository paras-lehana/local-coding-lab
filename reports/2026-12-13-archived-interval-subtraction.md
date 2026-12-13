# Archived Python interval subtraction and input preservation

The frozen interval task asks for the union of the base intervals
minus the union of the cuts, with sorted, merged output and no input
mutation. The grader makes two assertions in order. It compares the
returned intervals first, then verifies that both input lists and
their nested values match the original snapshot. We verified **21**
native replies and their original isolated verdicts. The evidence
contains **18** distinct selected implementations. This review
executed no candidate code.

**Qwen4 35B Q4 passed 105/105** with a fenced reply in **649.73 s**.
**Qwen3 4B Instruct Q6 passed 98/105** in **4.72 s**. Two of its
otherwise correct results changed the inputs. **Coder 14B Q4** matched
the expected interval output in **70/105** cases, yet passed the
complete contract in **11/105**. It changed its input on 59 cases
where it had already returned the right answer. Four deployments in
this archive exhibited that mutation failure.

LFM2.5 reached the frozen checker and failed 97 cases with a
`NameError`. Separate wrong intervals, mutation and runtime errors
when comparing the next settings. Failure counts are based on the
first failing assertion in each case. A wrong result may hide a
later mutation in the same call.

| Deployment | Complete | Equal result | Mutation after correct result | Wrong result | Other error | Unfenced | Original settings |
|---|---:|---:|---:|---:|---:|---|---|
| Qwen4 35B Q4, four GPU expert layers, high | 105/105 | 105 | 0 | 0 | 0 | No | [338aac6d](2026-12-06-qwen4-35b-q4-experts4-intervals3072-isolated-grade.json) |
| Qwen3 4B Instruct 2507 Q6, GPU | 98/105 | 100 | 2 | 5 | 0 | No | [be420564](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| Qwen3.5 4B Q6 CPU, full 12 | 72/105 | 72 | 0 | 33 | 0 | No | [773e369b](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |
| Qwen3.5 4B Q6 CPU, common coding | 72/105 | 72 | 0 | 33 | 0 | No | [9356c358](2026-12-03-qwen35-4b-q6-common-coding.json) |
| Qwen3.5 4B Q6 GPU33, full 12 | 67/105 | 67 | 0 | 38 | 0 | No | [36d4e074](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| Qwen3.5 4B Q6 GPU33, qualification | 67/105 | 67 | 0 | 38 | 0 | No | [f12aa101](2026-12-03-qwen35-4b-q6-gpu33-cpu4-qualification-coding.json) |
| Qwen3 8B Q4 GPU37 | 57/105 | 57 | 0 | 48 | 0 | No | [5469c8c2](2026-12-05-qwen3-8b-q4-gpu37-fixed12-partial.json) |
| Qwen3.5 2B Q6 GPU25 | 44/105 | 44 | 0 | 61 | 0 | No | [342272ed](2026-12-04-qwen35-2b-q6-full12.json) |
| Qwen3.5 0.8B Q8 CPU | 42/105 | 42 | 0 | 63 | 0 | No | [bcabaed5](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| Dhir 2B Q8, common CPU | 39/105 | 39 | 0 | 66 | 0 | No | [81db5e5d](2026-12-02-dhir-q8-common-coding.json) |
| Phi-4-mini Q6 CPU | 38/105 | 51 | 13 | 54 | 0 | Yes | [3eb74cab](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| Dhir 5B Q4, common CPU | 26/105 | 26 | 0 | 79 | 0 | Yes | [994ff18e](2026-12-03-dhir5-q4-common-coding.json) |
| Dhir 2B Q4, full 12 no repack | 26/105 | 26 | 0 | 79 | 0 | Yes | [d8099a68](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| Qwen3 1.7B Q6 GPU, off | 26/105 | 26 | 0 | 79 | 0 | No | [56be4cab](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| Qwen2.5-Coder 7B Q4 GPU5 | 24/105 | 32 | 8 | 73 | 0 | No | [5338ab14](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| Gemma 3 4B QAT Q4_0 GPU35 | 22/105 | 22 | 0 | 83 | 0 | No | [b77e11fc](2026-12-05-gemma3-4b-qat-gpu35-cpukv-intervals.json) |
| Dhir 2B Q4, common CPU | 11/105 | 11 | 0 | 94 | 0 | Yes | [8c21fc31](2026-12-02-dhir-q4-common-coding.json) |
| Dhir 2B Q4, full 12 stock repack | 11/105 | 11 | 0 | 94 | 0 | Yes | [e5aa03b2](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| Qwen2.5-Coder 14B Q4 CPU | 11/105 | 70 | 59 | 35 | 0 | No | [df019a5d](2026-12-10-three-model-isolated-coding-grades.json) |
| LFM2.5 1.2B Q6 CPU | 8/105 | 8 | 0 | 0 | 97 | No | [5e58835b](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| Dhir 2B Q4, common GPU | 5/105 | 5 | 0 | 100 | 0 | Yes | [489feb8d](2026-12-03-dhir-q4-gpu-common-coding.json) |

Use Qwen4 as the behavior reference and the faster Qwen3 4B result
as a comparison on the same held-out or editor task. Keep source
format, exact output and input preservation as separate assertions.
The 105 frozen checks cover a small integer domain. They leave
large-endpoint scalability open. Timing comparisons retain each
original runtime, placement, effort and resource condition.

[Original request and verdict hashes](2026-12-13-archived-interval-subtraction.json)
· [Frozen evaluator](../benchmarks/checks/coding-v1/suite.py)
