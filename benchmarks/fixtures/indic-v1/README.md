# Hindi and Hinglish diagnostic v1

Eight public, synthetic questions prepared2December2026. No model has been tested
by creating this fixture. This is a new diagnostic; it adds no points to the frozen
private/public/coding scores and changes no historical result. It is not a general
Hindi leaderboard or a safety benchmark. No private project files are included.

`cases.json` contains only IDs and question text plus fixture metadata. Send exactly
one case's `prompt` as user content. **Never send `checks.json` or this README to the
model.** `checks.json` is a declarative reviewer specification, not executable code
or a supported input to an existing grader. There is deliberately no new request
client, model launcher or automatic model-code executor in this fixture.

| ID | What it checks | Scope limit |
|---|---|---|
| INDIC-01 | Devanagari numerals, leading zero, JSON types | Three extracted values |
| INDIC-02 | Negation and conditional permission | Synthetic backup rule |
| INDIC-03 | Mixed-script paths and exact identifiers | Copy precision, not file access |
| INDIC-04 | Distinguish false/zero/empty string from null | Small merge contract |
| INDIC-05 | Known facts versus genuinely absent facts | JSON null abstention |
| INDIC-06 | Bilingual Python fix | Independent behavior checks require reviewed isolated execution |
| INDIC-07 | Stated precedence and obsolete/current source facts | Sources are inline in one prompt; not actual tool reads or changed-file testing |
| INDIC-08 | Hindi-to-English meaning and literal preservation | Human rubric; no exact-string translation oracle |

## Collection contract

Use the campaign's existing guarded collector and one owned engine. First prove that
the exact model/runtime supports its claimed text architecture, tokenizer and prompt
format. Native `/completion` is usable only with a verified native/plain-instruction
format or correct model chat template. Do not prepend a guessed ChatML template or
silently send a chat model's user text as an untemplated completion. A missing runtime
is an unsupported/unrun disposition, not a failed Hindi answer.

Suggested first manifest: seed73, deterministic/greedy where supported, one slot,
512 generated-token allowance and1200seconds per whole question. These are proposed
diagnostic settings, not evidence of an effective payload. Record actual controls and
allowance before collection. If a model requires a different supported reasoning
mode or more output, declare a separate arm rather than silently changing one case.
Plain greeting admission still has the existing600second practical ceiling.

Use each question independently, with no prior answers or caches carrying another
question's facts. Prefix cache reuse may still occur; log it. Save the exact sent
payload, tokenizer count, full response/stream, finish reason, visible answer, reasoning
channel, request time and contemporaneous RAM/VRAM/commit. A startup or resource stop
leaves an unscored incomplete case. Count completed questions separately from correctness.
Raw answers belong in a fresh ignored run directory, not this public fixture folder.

Small Qwen or Sarvam candidates can use these questions after native-format qualification.
Naming a model here does not assert runtime compatibility or language quality. A Dhir
candidate without a usable runtime remains unrun. Do not substitute another model and
keep the same identity. This set is short; it does not qualify long context or editor use.

## Review and scoring

Parse only delivered final content as one complete JSON object, rejecting duplicate
keys and non-whitespace trailing text. Do not extract a convenient JSON fragment from
prose or reasoning. Preserve the original output before review. A format failure may
still contain semantically correct facts: record format and semantics separately.
For strict type checks, Python `False == 0` must not make a boolean pass as a number.
JSON escapes that decode to the same string are allowed; do not normalize case,
Unicode code points, path separators or identifiers after decoding.

INDIC-01–05/07 use exact keys, types and expected decoded values. INDIC-06 requires
source review followed by the existing isolated grading workflow. Do not execute its
code on the Windows host, repair it before grading, or treat model-written tests as
the independent oracle. Its provided vectors distinguish boolean false from numeric
zero and check mutable identity; report syntax, behavior and allowed shape separately.
This fixture provides declarative assertions only; an isolated adapter must be prepared
and verified before any generated implementation is executed. If isolation is missing,
report behavior ungraded. INDIC-08 requires all six human rubric items; natural English
paraphrases are allowed. Literal checks alone cannot grade translation meaning.

Report a row per case: completed, JSON format, semantic/behavior result, per-assertion
failures, latency, output cap and evaluator identity. Do not average a six-item
translation rubric and nine coding vectors into an unexplained accuracy percentage.
An all-eight complete-pass fraction may be reported only after every required review
is complete, labelled this eight-case diagnostic. Incomplete cases are not semantic
failures. These public questions are development controls, not hidden held-out tasks.

Real file discovery, successful returned source ranges, changed-file rereads and
multi-turn context require the separate FILE-* and P6 fixtures. INDIC-07 cannot receive
credit for those capabilities just because it states the correct inline source mode.

## Vision and image-generation capability gates

This is text only. No images, projector, vision encoder, image endpoint or generation
backend are bundled. Before claiming vision support, verify official model architecture,
the exact runtime's encoder/projector compatibility, actual image delivery and meaningful
answers on a separately versioned image fixture. A model-name suffix, an accepted JSON
image field or OCR text already inserted by the client is insufficient proof.

Image generation needs an actual compatible generative image model/backend and an
image-producing endpoint/artifact. Text describing an image is not image generation.
No such test is implemented here. Record unsupported/unavailable vision or image
generation separately, without penalizing these text questions or implying support.

## Versioning

Freeze file hashes in each run manifest. Any prompt/assertion correction becomes a
new version or explicitly labelled revised diagnostic; preserve earlier answers.
Validation of this fixture's JSON and case IDs is preparation, not model performance.
