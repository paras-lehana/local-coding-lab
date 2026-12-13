# TypeScript pagination across 18 archived deployments

I matched each original user message to the frozen pagination question,
paired every final with the code selected for isolation, and checked each
outcome against its published hash. The archived runs used TypeScript
5.9.3 in an isolated namespace. Nine selected sources matched the
corresponding code byte for byte. The other nine differed only in outer
whitespace. Two pairs produced identical selected sources, so the 18
deployments represent 16 distinct implementations.
[Request, reply and checker hashes](2026-12-13-archived-typescript-pagination-comparison.json)

| Deployment | Strict compilation | Runtime | Total | Unfenced reply |
|---|---|---:|---:|---|
| [Qwen4 35B Q4 high, uncapped](2026-12-06-qwen4-35b-q4-experts4-ts_validation3072-isolated-grade.json) | Pass | 25/25 | **26/26** | No |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | TS2322 | 25/25 | 25/26 | No |
| [Flint 1.1 IQ2, greedy, 2.5 GiB resident cap](2026-12-12-flint11-matched-coding-isolated-grades.json) | Pass | 23/25 | 24/26 | Yes |
| [Flint 1.1 IQ2, greedy, 3.5 GiB resident cap](2026-12-12-flint11-matched-coding-isolated-grades.json) | Pass | 23/25 | 24/26 | Yes |
| [Flint 1.1 IQ2, publisher sampler](2026-12-12-flint11-publisher-sampler-isolated-grades.json) | TS2339 | 24/25 | 24/26 | Yes |
| [Qwen3.5 4B Q6, CPU](2026-12-03-qwen35-4b-q6-cpu4-full12.json) | Pass | 22/25 | 23/26 | Yes |
| [Qwen3.5 4B Q6, GPU33](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) | Pass | 22/25 | 23/26 | Yes |
| [Phi-4-mini Q6](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) | TS2322 | 21/25 | 21/26 | No |
| [Phi-4-mini Q8](2026-12-05-phi4-mini-instruct-q8-selected-coding.json) | TS2322, TS2345, TS2365 | 20/25 | 20/26 | No |
| [Qwen3.5 2B Q6](2026-12-04-qwen35-2b-q6-full12.json) | TS2322, TS2365 | 20/25 | 20/26 | Yes |
| [Qwen3 1.7B Q6, thinking off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | Pass | 18/25 | 19/26 | Yes |
| [Phi-4-mini Q4](2026-12-05-phi4-mini-instruct-q4-selected-coding.json) | Pass | 8/25 | 9/26 | No |
| [Dhir 2B Q4, repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | Pass | 5/25 | 6/26 | No |
| [Dhir 2B Q4, no repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | TS2322, TS2339 | 1/25 | 1/26 | No |
| [Qwen3 1.7B Q6, thinking cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | TS2322 | 1/25 | 1/26 | Yes |
| [Qwen2.5-Coder 7B Q4](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | TS2322, TS2339 | 0/25 | 0/26 | No |
| [Qwen3.5 0.8B Q8](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) | Fail | 0/25 | 0/26 | No |
| [LFM2.5 1.2B Q6](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) | TS2391 | 0/25 | 0/26 | No |

Qwen4 passed every frozen check after the evaluator extracted its fenced
source. The raw answer broke the source-only instruction. Qwen3 4B
Instruct 2507 also passed all runtime checks. Its return path allowed a
nullable type into a required numeric field, so strict compilation
failed. The frozen checker permits emission despite type errors to
measure runtime separately. Its `25/26` therefore records a failed
requirement even though all emitted-code checks passed.

Flint's two greedy profiles emitted the same code and rejected both a
valid trimmed number with leading zeroes and the maximum safe integer.
The publisher sampler accepted those inputs and rejected explicit
`undefined` instead of using the defaults. It also accessed a property
before narrowing the union. Both samplers scored `24/26`, with different
review and repair work.

Both Qwen3.5 4B profiles emitted identical code and passed strict
compilation. They accepted `null` as a default and a fractional number
as valid. The three `0/26` deployments raised a TypeError in every
runtime check. Their first failures differed. Coder 7B appended to an
uninitialized value, Qwen3.5 0.8B applied string `trim` to the input
object, and LFM2.5 supplied no callable implementation.

For repository code that parses request parameters, keep the source
format, strict compiler gate, valid boundary inputs, and invalid values
visible as separate results. These are historical single-question
runs with different settings, so their scores apply to this contract
and do not establish a whole-model ranking or an editor result.
[Frozen checker](../benchmarks/checks/coding-v1/evaluate_js.cjs)
· [Receipt reader](../scripts/review_typescript_pagination_checks.py)
