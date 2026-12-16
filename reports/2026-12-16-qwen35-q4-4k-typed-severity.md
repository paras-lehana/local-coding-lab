# Qwen3.5 Q4 matches image extraction and fails image omission

At 4K CPU context with the same projector and severity enum, Qwen3.5 0.8B
Q4_K_M extracted **12/12** diagnostic fields from the screenshot. It also
returned one invented warning when the request contained no image. Q6_K
and Q8_0 both returned the exact empty list on that control. All three
replies were valid JSON and preserved null for the redacted build commit.

The exact omitted-image prompt is queued with an added host media-absence
sentence. One attempt deferred before review after claiming the compact
slot. Its retry collected 174 samples with a **4.345 GiB** RAM peak against
the **5.25 GiB** reserve. Both sent zero requests. The prompt change still
needs a response before its effect can be scored.
[Admission evidence](2026-12-16-qwen35-q4-media-cue-admission-pair.json)

The subsequent paired cue and empty-array schema scope deferred twice
before generation. The second attempt passed the worker handoff and
lost physical RAM headroom before review. The Qwen3 Q8 CPU 2K cache
comparison then ran in the same slot with its established entry floors.
[Paired scope admission](2026-12-16-qwen35-q4-omission-pair-admission.json) · [Next native comparison](2026-12-16-qwen3-q8-inventory-f16-kv-native.md)

The next eligible pair returned the exact empty array and null build
commit in both arms. Adding the host sentence used **131 input tokens**
and finished in **1.158 s**. The empty-array schema kept the original
**114 input tokens** and finished in **1.095 s**. The server decoded zero
image tokens for each request. This is one observed improvement in
the cue-only arm and an application-enforced shape in the schema arm.
[Exact paired requests and grades](2026-12-16-qwen35-q4-omission-prompt-and-schema-native.json)

| Weight | Screenshot fields | No-image diagnostics | Image / omission wall time | Peak working set |
|---|---:|---:|---:|---:|
| Q4_K_M | 12/12 | **1 invented** | 19.21 s / 2.98 s | 0.933 GiB |
| Q6_K | 12/12 | 0 | 20.50 s / 1.37 s | 1.032 GiB |
| Q8_0 | 12/12 | 0 | 23.58 s / 2.75 s | 1.191 GiB |

The request payloads matched except for the model aliases. All three
models decoded **882 native media tokens in 56 batches** for the image.
The no-image requests decoded zero media tokens. These are separate
runs of one fixture, so the observed wall times do not establish a
stable speed ranking. Q4's actual collector allowance was **75 seconds**
in a **240-second** Job. The Q6 and Q8 collector allowance was 600 seconds.
Every reply shown here completed within 75 seconds, preserving the useful
comparison of response behavior. The Q4 model also used the same working
set and Job commit caps as the Q8 pair.

The extra path, line, column and warning in Q4's no-image response have
no source in the request. A valid object and a perfect screenshot score
therefore do not establish correct abstention when media is missing.
The isolated Q4 Job closed empty, tracked Windows events matched, and
the weighted queue resumed.

[Exact Q4 capture](2026-12-16-qwen35-q4-4k-typed-severity-native.json)
? [Source and native-media audit across Q4, Q6 and Q8](2026-12-16-qwen35-q4-4k-typed-severity-audit.json)
? [Q8 and Q6 comparison](2026-12-16-qwen35-q8-4k-typed-severity.md)
? [Canonical adoption](2026-12-16-qwen35-q4-4k-typed-severity-adoption.json)
