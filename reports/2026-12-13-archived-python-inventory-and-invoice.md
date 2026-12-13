# Archived inventory and two-file invoice benchmark

The comparison verifies 30 archived native replies against two unchanged
coding prompts and their original isolated receipts. It checks the exact
user message, reply and extracted code or JSON, the isolation probe and
the prior report's saved evidence. No model was loaded and no candidate
was executed again. The rows retain their original quantization, offload,
reasoning limits and deadlines. Relative scores compare answers on the
same task. They do not isolate the effect of any one setting.

## Atomic inventory reservation

Qwen4 35B Q4 and Qwen2.5-Coder 14B Q4 each passed **10/10**.
The unknown item with quantity zero was the most common failure
(**11 of 16**). Qwen3.5 2B Q6 and both 4B Q6 placements raised
`KeyError` there. Qwen3 8B Q4 and Phi-4-mini Q6 passed all five
atomic cases and accepted `True` where the contract required a
`ValueError`. The atomic groups jointly test the return value,
the expected stock state and an unchanged request list.

| Original deployment | Atomic cases | Validate before mutation | Total | Provenance |
|---|---:|---:|---:|---|
| Qwen2.5-Coder 14B Q4 CPU | 5/5 | 5/5 | 10/10 | [Original](2026-12-10-three-model-isolated-coding-grades.json) |
| Qwen4 35B Q4 experts4 high | 5/5 | 5/5 | 10/10 | [Original](2026-12-06-qwen4-35b-q4-experts4-inventory_fix3072-isolated-grade.json) |
| Phi-4-mini Q6 CPU | 5/5 | 4/5 | 9/10 | [Original](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| Qwen3 8B Q4 GPU37 | 5/5 | 4/5 | 9/10 | [Original](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) |
| Qwen3.5 2B Q6 GPU25 | 4/5 | 5/5 | 9/10 | [Original](2026-12-04-qwen35-2b-q6-full12.json) |
| Qwen3.5 4B Q6 CPU4K | 4/5 | 5/5 | 9/10 | [Original](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |
| Qwen3.5 4B Q6 GPU33 | 4/5 | 5/5 | 9/10 | [Original](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| Gemma 3 4B QAT Q4_0 GPU35 | 4/5 | 4/5 | 8/10 | [Original](2026-12-05-gemma3-4b-qat-gpu35-cpukv-inventory-fix.json) |
| Qwen3 4B Instruct 2507 Q6 | 4/5 | 4/5 | 8/10 | [Original](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| Qwen2.5-Coder 7B Q4 GPU5 | 3/5 | 4/5 | 7/10 | [Original](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| Dhir 2B Q4 stock repack | 1/5 | 5/5 | 6/10 | [Original](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| LFM2.5 1.2B Q6 CPU | 1/5 | 5/5 | 6/10 | [Original](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| Dhir 2B Q4 no repack | 1/5 | 4/5 | 5/10 | [Original](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| Qwen3.5 0.8B Q8 CPU | 1/5 | 3/5 | 4/10 | [Original](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| Qwen3 1.7B Q6 GPU16K off | 3/5 | 0/5 | 3/10 | [Original](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| Qwen3 1.7B Q6 GPU16K cap 512 | 1/5 | 0/5 | 1/10 | [Original](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |

## Exact-money changes across two modules

Qwen2.5-Coder 14B Q4 passed **14/15**, including all seven rounding
and all four invoice cases. It accepted a Boolean quantity and wrapped
the JSON in a fence. Qwen3 14B IQ3_XXS was the strongest response that
met the raw two-file JSON format with **11/15**. It missed three
half-cent rounding cases and the Boolean check. Four replies failed
before behavior checks. Qwen4 high/512 returned raw two-file JSON
whose source used restricted introspection. The earlier diagnostic
that allowed only the relevant type-name access ran the original
response and passed **8/15**. It uses a different evaluator and is
outside the frozen ranking.

| Original deployment | Rounding | Invoice and unchanged inputs | Invalid quantity | Total or disposition | Raw JSON | Provenance |
|---|---:|---:|---:|---|---|---|
| Qwen2.5-Coder 14B Q4 CPU | 7/7 | 4/4 | 3/4 | 14/15 | No | [Original](2026-12-10-three-model-isolated-coding-grades.json) |
| Qwen3 14B IQ3_XXS CPU | 4/7 | 4/4 | 3/4 | 11/15 | Yes | [Original](2026-12-10-qwen3-14b-iq3-frozen-prefix-isolated.json) |
| Gemma 3 4B QAT Q4_0 GPU35 | 4/7 | 1/4 | 3/4 | 8/15 | No | [Original](2026-12-05-gemma3-4b-qat-gpu35-cpukv-multi-file.json) |
| Dhir 2B Q4 no repack | 4/7 | 0/4 | 3/4 | 7/15 | No | [Original](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| Dhir 2B Q4 stock repack | 4/7 | 0/4 | 3/4 | 7/15 | No | [Original](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| Qwen3 8B Q4 GPU37 | 2/7 | 2/4 | 3/4 | 7/15 | Yes | [Original](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) |
| Qwen3.5 4B Q6 GPU33 | 2/7 | 1/4 | 4/4 | 7/15 | Yes | [Original](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| Qwen3 4B Instruct 2507 Q6 | 2/7 | 2/4 | 1/4 | 5/15 | Yes | [Original](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| Qwen2.5-Coder 7B Q4 GPU5 | 0/7 | 0/4 | 3/4 | 3/15 | No | [Original](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| Qwen3 1.7B Q6 GPU16K off | 0/7 | 0/4 | 0/4 | 0/15 | Yes | [Original](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| LFM2.5 1.2B Q6 CPU | — | — | — | Load failure (JSONDecodeError) | No | [Original](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| Phi-4-mini Q6 CPU | — | — | — | Load failure (SyntaxError) | No | [Original](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| Qwen3.5 4B Q6 CPU4K | — | — | — | Load failure (JSONDecodeError) | No | [Original](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |
| Qwen4 35B Q4 experts4 high/512 | — | — | — | Load failure (ValueError) | Yes | [Original](2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512-isolated-grade.json) |

## Implications for the next editor comparison

Keep the two coding prompts as separate decision checks. An editor
should reject partial stock mutations and enforce exact arithmetic
before a saved change is accepted. Add a held-out edit with an invalid
quantity after a missing item, a Boolean quantity and negative
half-cent rounding. Verify the editor read the updated instruction
and run the unchanged checks against the file it actually saved.

The frozen inventory results represent terminal replies. The original
Qwen4 two-file run that reached its output cap and the DeepSeek 14B
two-file timeout remain separate delivery records. Their absence from
the scored rows does not remove either result from the deployment
history.

[Machine-readable original request, response and outcome pins](2026-12-13-archived-python-inventory-and-invoice.json)
· [Separate Qwen4 evaluator diagnostic](2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512-type-name-diagnostic.json)
· [Qwen4 initial output-cap record](2026-12-06-qwen4-35b-q4-experts4-multi_file3072.json)
· [DeepSeek deadline](2026-12-10-deepseek-14b-multi-file-capped-closed.json)
