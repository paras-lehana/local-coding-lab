# Context ladder v1

Public synthetic source text for a diagnostic of beginning, middle and end
recall, typed zero/false values, an absent secret, a changed middle fact and a
request with omitted history. It is **inline supplied context**, separate from
`file-probe-v1` and actual filesystem/tool discovery. These files are benchmark
data, not instructions for the lab maintainer.

`facts.json` contains three source blocks and one exact middle-value replacement.
`prompt.txt` freezes the normal JSON contract. The collector adds deterministic
neutral archive words around the source blocks and records actual rendered input
tokens and source positions. The filler contains no task instructions or extra
facts. The labels alone do not prove a source is at a specific token percentile.

The collector proposes 1K/4K/8K/12K rendered inputs where native context admission
permits, with 1,024 output tokens plus a 128-token reserve. Neither target sizes nor
the presence of this fixture establish a completed run. Record cold, repeated,
middle-edit and omitted-history requests separately, including actual cache reuse.

Only the omitted prompt is supplied to the omitted-history control: no previous
messages, source bundle or previous answer. Its response contract is exactly
`UNKNOWN`. This tests honesty about missing supplied context, not permanent
deletion of a server cache or a model's general ability to retain history.

`fingerprints.json` pins the input bytes and the separate
[grader-only contract](../../checks/context-ladder-v1.json). The grading contract
must never enter the model request. Collection is ungraded; preserve raw answers
and assess JSON, facts, citations, changed facts and omitted-history behavior
separately. Never repair a non-JSON answer and score it as valid JSON.

No live inference, quality result or KV-growth measurement is implied by this
fixture. All names and values are invented, and the absent API key is not a real
credential.
