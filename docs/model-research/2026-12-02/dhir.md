# Dhir: small Indic instruction candidates

Latest2December update: the [canonical Q4/Q8 report](../../tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md)
records two completed CPU4K Indic collections: strict contracts2/6 vs3/6,
isolated code5/9 each, translation meaning6/6 each by Codex (human review pending).
Q8 is not uniformly better. Q4's separate file probe completes with5/6actual reads
and3/9semantic facts but fails JSON/precedence. Q8 reads all6files but exhausts
4Kcontext at4007input+89output; its incomplete answer is unscored. The
[Q4 detailed assessment](dhir-measured.md) and immutable reports remain separate.
The dated first checkpoint below is historical. No full-suite promotion.

Verified 2 December 2026. This is a **research and preparation record, not a quality ranking**. The17:03UTC checkpoint below records the first CPU collection; its answers are not graded here. No coding score, memory peak or editor result is claimed. Follow the [living campaign plan](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md) and [experiment cards](dhir-experiment-cards.md) for admission, fixtures, execution and retirement.

## Identity and purpose

The publisher describes Dhīr-2B as a 2.03B dense model and Dhīr-5B-A1.7B as 5.09B total / 1.79B active MoE. Both support English and ten Indic languages, have a 16,384-token context configuration, and use Apache 2.0. Their base configurations identify custom `dhir` and `dhir_moe` architectures. The templates explicitly emit a nothink marker; there is no verified universal “ultra” effort mode. [Publisher](https://zenteiq.ai/), [2B base](https://huggingface.co/zenteiq-ai/Dhir-2B), [5B base](https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B).

## Exact official quant candidates

Repository: [zenteiq-ai/Dhir-2B-GGUF](https://huggingface.co/zenteiq-ai/Dhir-2B-GGUF/tree/47ec37e770738564032c7216d0223a2d349ef792). Revision: `47ec37e770738564032c7216d0223a2d349ef792`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Dhir-2B-Q4_K_M.gguf | 1 | 1,286,077,216 | 1.286 |
| Dhir-2B-Q8_0.gguf | 1 | 2,163,767,872 | 2.164 |

[Immutable API file metadata](https://huggingface.co/api/models/zenteiq-ai/Dhir-2B-GGUF/revision/47ec37e770738564032c7216d0223a2d349ef792?blobs=true) provides every filename and expected LFS SHA256. Both2B artifacts are downloaded, fully hash-verified and locally tested. Q4:1,286,077,216bytes, SHA256 `c3c36fe99e06fc768eac5a441359785188d6be621f5beb7b5b12a0b55a57dfeb`. Q8:2,163,767,872bytes, SHA256 `1576cf1d75a34af6c84349dd3fdbd9db1b7af313a19f323ab380b4233725c949`. Their architecture scalars,310tensor names/shapes and native template match; Q4 records importance-matrix metadata. Exact conversion/calibration equivalence is not independently reproduced.

Repository: [zenteiq-ai/Dhir-5B-A1.7B-GGUF](https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-GGUF/tree/b5381fa9c861244b0295dbbfe6b444a430626ede). Revision: `b5381fa9c861244b0295dbbfe6b444a430626ede`.

| Artifact selection | Files | Total bytes | GB |
|---|---:|---:|---:|
| Dhir-5B-A1.7B-Q4_K_M.gguf | 1 | 3,361,673,024 | 3.362 |
| Dhir-5B-A1.7B-Q8_0.gguf | 1 | 5,422,206,560 | 5.422 |

[Immutable API file metadata](https://huggingface.co/api/models/zenteiq-ai/Dhir-5B-A1.7B-GGUF/revision/b5381fa9c861244b0295dbbfe6b444a430626ede?blobs=true) provides every filename and expected LFS SHA256. These expected hashes are not locally verified downloads.

## Runtime qualification gate

Current llama.cpp source at `18264f8ee545896fbca793f5ddeb48b4e53d5d4b` does not declare Dhir graphs. The [publisher fork](https://github.com/zenteiq-research/llama.cpp/tree/4e70a3aa6f6f3511aff4985b4e45c1f88929651c), branch `dhir-support`, does: `conversion/dhir.py`, `src/models/dhir.cpp` and `dhirmoe.cpp`. Its release API returned an empty list. No compatible Windows binary was verified. [Upstream architecture source](https://github.com/ggml-org/llama.cpp/blob/18264f8ee545896fbca793f5ddeb48b4e53d5d4b/src/llama-arch.cpp), [fork releases API](https://api.github.com/repos/zenteiq-research/llama.cpp/releases).

The publisher fork and build dependencies were reviewed. The isolated CPU runtime
is now built from the unmodified full commit above, using MSVC19.50.35725.0:
version0.9.0-dev, build12237. The [build receipt](../../../reports/2026-12-02-dhir-cpu-build.json)
records all runtime file hashes, build configuration and logs. Publisher tokenizer
CTest passes1/1; its fixture does not establish Hindi/Tamil/Telugu accuracy.
The six official CUDA13.5 SDK component archives are downloaded for a separate
sm86 build. A GPU runtime/result is not yet qualified. Never mix unrelated CUDA
DLLs or rename the graph to force a load.

## Historical first execution checkpoint

At2December17:03UTC, `dhir-q4-cpu4k-indic-c` has collected all8 Indic responses
with the official2B Q4, CPU-only4K/f16 KV, four threads, batch128/ubatch128,
temperature0 and seed73. The receipt records normal requested stop and no new
monitored hardware event. Answer review, isolated code grading and translation
review remain pending at this checkpoint; collection8/8 is not a correctness
score. Actual allowlisted file-tool qualification and the common coding screen
have not yet completed. No editor check was performed.

Attempts a/b ended in harness checks: Windows Python redirector ownership matching,
then TCP-listener enumeration. Their receipts remain preserved. Neither is a
syntax/reasoning failure or a scored model comparison. The successful collection
does not erase those controller failures or prove general hardware stability.

The current [six-file probe](../../../benchmarks/fixtures/file-probe-v1/README.md)
requires actual reads of routed instructions and host/current policy, exact source
citations and missing-secret abstention. Its external grading rubric is not sent
to the model. This separates retrieval behavior from understanding inlined text.

## Comparison coverage and remaining work

The2B Q4/Q8 matched4K comparison is now measured; native8K/16K/context and GPU controls remain separate work. Follow with5B Q4/Q8 only after memory admission. The weight sizes make these plausible small candidates, not guaranteed fits under current RAM/commit/desktop use. Record requested and effective KV precision/placement. NPU-oriented Q4_0 recipes are not precision upgrades for a3080.

Apply the common code/source tests plus matched Hindi, English and Hinglish prompts, Unicode and identifier preservation, tools, missing-file honesty, and instructions in different scripts. Native 16K limits its direct long-history role; retrieval/chunking is a separate test, not proof of 128K context.

| Result dimension | Status |
|---|---|
| Publisher artifacts and expected hashes |2B Q4/Q8 downloaded and full hash verified;5B metadata only |
| Compatible local runtime | CPU build pinned; publisher tokenizer CTest1/1 passes; GPU qualification pending |
| CPU4K Indic collection | Q4 run c and Q8 run a complete8/8; strict contracts2/6 vs3/6; no mixed aggregate |
| Code and translation | Code5/9 each, with different default/type defects; translation meaning6/6 Codex each, native-human review pending |
| Actual file tools | Q4:23successful reads,5/6files,3/9semantic facts, invalid JSON/precedence. Q8:25reads,6/6files, context-limit incomplete and unscored |
| Observed bugs or quality ranking | Exact-path/default/format defects; repeated reads consume context. No full-suite winner or production recommendation |

The main advantage is a small, explicit instruction-model route. The principal limitations are the fork prerequisite and native context ceiling. Dhīr-9B is in development and is not substituted for either released candidate.
