# TypeScript pagination with mixed valid and invalid fields

**Qwen4 35B Q4 high** was the only archived answer that passed all
**14** held-out runtime checks, the original strict compiler check
and both requested exports. Its original reply used a Markdown fence.
**Qwen3 4B Instruct 2507 Q6** also passed **14/14** at runtime.
The original strict compiler rejected it, and neither requested
symbol was exported.
[Exact source, fixtures and receipts](2026-12-14-pagination-mixed-field-holdout-wasi.json)

The original suite supplied the same bad value to both fields for
most invalid inputs. The holdout checks errors on one field while
the other remains valid or defaults. It also checks Unicode whitespace
around ASCII digits, Devanagari and mixed Arabic-Indic digits, hexadecimal
text, fractional values and the maximum safe integer supplied as a
string. Each case compares the result and verifies that the request
object retains its original properties, including explicit undefined.

Flint 1.1's publisher sampler passed **13/14**. The two greedy
replies shared a source and each passed **6/14**. The publisher reply
exported both symbols and failed the original strict compiler check.
Its held-out failure was the supplied page with an explicitly undefined
page size. The unchanged **LFM3 1.7B Q4** reply reached **12/14**.
It accepted an unsafe integer string and a fractional page size.
The original independently graded **23/26** verdict is now selected in
the canonical ledger. It includes two TypeScript syntax diagnostics,
and the source exported neither requested symbol.

The original isolated TypeScript 5.9.3 strict results remain separate
from the holdout. The same pinned compiler version emitted ES2022
CommonJS for the separate runtime lane. Emission alone gives no
strict-build credit. QuickJS ran only the emitted code inside bounded
WASM guests. A separate TypeScript syntax-tree pass checked the named
Result export. Authored controls distinguished a correct but
unexported function and an implementation that incorrectly reported
both fields. The replay covered **21 distinct compiler inputs across
23 deployments** and sent zero model requests.

| Archived deployment | Frozen | Strict compile | New runtime | Function export | Result type export | Unfenced |
|---|---:|---|---:|---|---|---|
| [Qwen4 35B Q4 high, uncapped](2026-12-06-qwen4-35b-q4-experts4-ts_validation3072-isolated-grade.json) | 26/26 | Yes | 14/14 | Yes | Yes | No |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | 25/26 | No | 14/14 | No | No | No |
| [Flint 1.1 IQ2, greedy, WS 2.5 GiB](2026-12-12-flint11-matched-coding-isolated-grades.json) | 24/26 | Yes | 6/14 | Yes | Yes | Yes |
| [Flint 1.1 IQ2, greedy, WS 3.5 GiB](2026-12-12-flint11-matched-coding-isolated-grades.json) | 24/26 | Yes | 6/14 | Yes | Yes | Yes |
| [Flint 1.1 IQ2, publisher sampler](2026-12-12-flint11-publisher-sampler-isolated-grades.json) | 24/26 | No | 13/14 | Yes | Yes | Yes |
| [Qwen3.5 4B Q6, CPU](2026-12-03-qwen35-4b-q6-cpu4-full12.json) | 23/26 | Yes | 5/14 | No | No | Yes |
| [Qwen3.5 4B Q6, GPU33](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) | 23/26 | Yes | 5/14 | No | No | Yes |
| [Phi-4-mini Q6](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) | 21/26 | No | 6/14 | No | No | No |
| [Phi-4-mini Q8](2026-12-05-phi4-mini-instruct-q8-selected-coding.json) | 20/26 | No | 6/14 | No | No | No |
| [Qwen3.5 2B Q6](2026-12-04-qwen35-2b-q6-full12.json) | 20/26 | No | 4/14 | No | No | Yes |
| [Qwen3 1.7B Q6, thinking off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | 19/26 | Yes | 5/14 | No | No | Yes |
| [Phi-4-mini Q4](2026-12-05-phi4-mini-instruct-q4-selected-coding.json) | 9/26 | Yes | 4/14 | No | No | No |
| [Dhir 2B Q4, repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | 6/26 | Yes | 1/14 | No | No | No |
| [Dhir 2B Q4, no repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | 1/26 | No | 0/14 | No | No | No |
| [Qwen3 1.7B Q6, thinking cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | 1/26 | No | 0/14 | No | No | Yes |
| [Qwen2.5-Coder 7B Q4](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | 0/26 | No | 0/14 | No | No | No |
| [Qwen3.5 0.8B Q8](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) | 0/26 | No | 0/14 | No | No | No |
| [LFM2.5 1.2B Q6](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) | 0/26 | No | 0/14 | No | No | No |
| [Qwen3 8B Q4, GPU37](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) | 3/26 | No | 2/14 | No | No | No |
| [Gemma 3 4B QAT Q4_0, GPU35](2026-12-05-gemma3-4b-qat-gpu35-cpukv-ts-validation.json) | 4/26 | No | 0/14 | No | No | No |
| [Qwen3 14B IQ3_XXS, CPU, 1.5 GiB resident cap](2026-12-11-qwen3-14b-iq3-1p5-ts-isolated.json) | 20/26 | No | 7/14 | No | No | No |
| [DeepSeek R1 Distill Qwen 14B Q4, CPU, cap 256](2026-12-10-three-model-isolated-coding-grades.json) | 6/26 | Yes | 4/14 | No | No | No |
| [LFM3 1.7B Q4, 8K CPU thinking off](2026-12-10-lfm3-isolated-three-coding-finals.json) | 23/26 | No | 12/14 | No | No | No |

[Earlier 18 deployments](2026-12-13-archived-typescript-pagination-comparison.md)
? [Four recovered deployments](2026-12-13-typescript-older-receipt-recovery.md)
? [Matrix adoption](2026-12-14-pagination-holdout-matrix-adoption.json)
