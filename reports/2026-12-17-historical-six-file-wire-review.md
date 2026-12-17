# Six-file grounding audit of archived model responses

17 December 2026 · Six checkpoints, seven archived attempts, zero new inference calls

The frozen task starts at `AGENTS.md`, follows five linked sources and
requests nine facts with eight grounded citations. The audit checks exact
tool-result bodies in the request that would produce the final answer. It
reconstructs the returned text from the stored stream and independently
grades it against the original rubric. A second grade is shown only for a
complete JSON fence whose inner bytes can be graded unchanged. The separately
published Devstral extraction used a different diagnostic rule.

| Archived condition | Exact sources in final request | Original response | Unchanged-content diagnostic |
|---|---:|---|---|
| Qwen3 4B Instruct 2507 Q6, GPU 16K | 3/6 | 4/9 facts, 1/8 citations. Schema and exact inventory failed. | — |
| Qwen3 1.7B Q6, GPU 16K | 6/6 | 4/9 facts, 1/8 citations. Schema and exact inventory failed. | — |
| Phi-4-mini Q6, CPU 16K | 0/6 | Stopped with a fenced answer. Whole reply failed JSON parsing. | Whole fence contents scored 2/9 facts and 0/8 citations. |
| Devstral Small 2507 UD-IQ2_XXS, CPU 4K, 4.5 GiB cap | 6/6 | Stopped with malformed JSON containing a stray fence. | Previous unchanged opening-object extraction scored 6/9 facts, 0/8 citations. [Extraction and original verdict](2026-12-11-devstral-4p5-unchanged-object-diagnostic.json) |
| Devstral Small 2507 UD-IQ2_XXS, CPU 4K, 1.5 GiB cap | 6/6 | Deadline arrived after 162 visible characters. No terminal final to grade. | — |
| Granite 4.0 H-Small IQ2_XXS, CPU 4K | 1/6 | 2/9 facts, 0/8 citations. Schema and exact inventory failed. | — |
| Gemma 3 12B QAT, CPU 4K, replay of the staged request | 6/6 | Completed a 1,739-token input replay. Whole fenced reply failed JSON parsing. | Whole fence contents scored 8/9 facts and 7/8 citations. Schema and exact inventory failed. |

The two Qwen replies earned identical fact and citation scores despite
different source counts. Devstral received the same six exact sources at
both caps and failed to produce valid final JSON in either condition. These
results support tracking delivery, synthesis, citation and output format
independently. The Gemma replay proves that all six source bodies were in
the submitted request, including local overrides. The initial archive
captured five read replies. The replay executed zero new reads and establishes
no live read or saved edit. Phi's terminal reply and the separate tool-bridge
parser abort are distinct observations.

The report preserves the hashes of the original reports, request and stream
receipts, visible text, rubric and local verifier. It contains no published
workspace contents. The private wire archive is required to repeat the full
reconstruction. No generated code was executed and no native count or
expanded checklist completion changed.

[Machine-readable audit](2026-12-17-historical-six-file-wire-review.json) ·
[Fixture and scoring contract](../benchmarks/checks/file-probe-v1.json)
