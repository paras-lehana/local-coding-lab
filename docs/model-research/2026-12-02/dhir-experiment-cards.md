# Dhir experiment cards: 2 December 2026

Predeclared before loading. These cards supplement the [research record](dhir.md)
and [campaign](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md).

## Why start here

Official 2B Q4/Q8 artifacts provide a small instruction-model and precision
comparison while available system commit is around4GiB. The16K native ceiling
means this is a small-model/Indic control, not a128K replacement. The publisher
fork is required; build all CPU components from one pinned source first. GPU
qualification remains separate until a compatible CUDA toolchain is verified.
Do not use unrelated prebuilt CUDA DLLs with this fork.

Preparation checkpoint2December17:03UTC: the official2B Q4 artifact is fully
hash-verified; the isolated CPU runtime is built from unmodified fork
`4e70a3aa6f6f3511aff4985b4e45c1f88929651c`, with a [build receipt](../../../reports/2026-12-02-dhir-cpu-build.json).
The publisher tokenizer CTest passes1/1; that fixture is not an Indic accuracy test.
Run c collected8/8 Indic answers and stopped normally. Its subsequent
[reviewed result](dhir-measured.md) is2/6 exact deterministic contracts,5/9
isolated code vectors and6/6 Codex AI translation criteria; human translation
validation and a full eight-case total remain pending. Runs a/b ended in controller
ownership and listener checks, not scored model-quality failures.

Later2December checkpoint: Q8 is verified and its paired Indic run is reported:
3/6 strict contracts,5/9 isolated code vectors and6/6 AI-only translation criteria.
Q4/Q8 actual-file probes also completed collection/review. Q4 supplied an answer
after178.344s with manually visible facts3/9, required reads5/6, field mappings0/8
and invalid JSON. Q8 delivered6/6 sources but filled4096 context after219.078s;
its final answer and correctness/JSON grades remain incomplete/unscored. The
earlier Q4 file-a commit rejection is a separate pre-load result. Native tool
transport works; correct use and completed output are separate gates. Six
CUDA13.5 SDK archives are downloaded; no GPU qualification result is claimed.

| Card | Question and settings | Exit evidence |
|---|---|---|
| DH00 | Pin fork4e70a3aa; CPU Release, no dependency downloads, server-only target, two compiler jobs | Done: build configuration/log/hash, --version/--help, publisher tokenizer CTest1/1 pass |
| DH01 | 2B Q4, CPU4K/f16KV, t4/b128/u128, seed73/T0, native nothink | Indic cold/warm greeting0.703s each. Telemetry file twin delivers5/6 sources but completed final fails JSON/precedence; facts3/9 manually, field mappings0/8. Earlier file-a rejected before load |
| DH02 | Same profile, eight Indic questions | Collected8/8; deterministic2/6; unchanged reviewed code5/9 isolated vectors; translation6/6 AI-only criteria, human validation pending. No combined full-eight score |
| DH03 | Same profile, common intervals/TTL/async-pool/deep-merge screen | Unchanged frozen questions; all visible answers reviewed before isolated grading; incomplete cases unscored |
| DH04 | Q8 with matched DH01/DH02 settings; DH03 still pending | Verified. Indic3/6 strict,5/9 code,6/6 AI translation; file coverage6/6 but final context-limited/unscored. No general precision advantage established |
| DH05 | Q4 q8KV4K versus16K; then Q8 if admitted | Explicit precision change; empty/populated cache allocation and actual prompt tokens; simple anchored recall and changed-fact tests |
| DH06 | GPU Q4/Q8 after supported CUDA build and CPU/GPU parity check | GPU qualification unrun; record full-device/process VRAM, actual layers, commit, greeting and same screen; no claim CPU was a GPU benchmark |
| DH07 | 5B MoE Q4 thenQ8 | Fresh architecture/template admission, same screens before any larger suite |

Do not run all combinations if qualification fails. Record why each remaining
card is pending. A failure to call a file tool is a measured integration result,
not a silent substitution of inline file text. Larger public/private suites need
their actual input plus output reserve within16K; record context rejection rather
than truncate the frozen questions. The 12 short coding cases remain applicable.

DH01 uses [file-probe-v1](../../../benchmarks/fixtures/file-probe-v1/README.md):
six allowlisted source files, a saved question and raw file hashes. Supply the
entry-document path and tools; do not inline all files or expose the external
grader rubric. Preserve successful read inventory and tool failures. The mixed
Hindi/Hinglish instructions, missing-secret abstention and host-policy override
test source use independently of the eight Indic questions.

## Memory estimates to validate

Publisher2B config:28layers,8KVheads,128head dimension. Ordinary f16 K+V storage
is28*8*128*2*2=114,688bytes per token:448MiB at4096 and1792MiB at16384, before
alignment/metadata/workspace. q8_0 block overhead means roughly53.125% of f16,
not exactly half. The two4K file-probe loader logs now confirm448MiB CPU f16 KV
(224MiB K plus224MiB V) allocated before prompts.16K and q8 values remain
estimates until measured; fixed allocation does not prove resident memory or
retention as occupied tokens increase.
Mapped weights still consume resident RAM when touched; they are not all private
commit. Monitor system commit separately. CPU qualification requires at least5/6GiB
availableRAM forQ4/Q8 and3GiBavailablecommit at4K. At16K f16, Q4 requires7GiB
available RAM and Q8 requires8GiB; both require4.5GiB available commit. Any16K q8
profile must receive its own admission estimate and measured validation; the
earlier3.5GiB commit estimate is not a tested guarantee or permission to lower
floors. Stop floors remain2.5GiBRAM/1GiBcommit/400MiBVRAM.
No app closures or pagefile/hardware changes are authorized by these cards.

Reserved context is not remembered history: llama-server receives the messages
and files supplied by its client. Measure allocated KV separately from occupied
tokens and actual file rereads. This model does not have a verified high/xhigh
thinking control. Do not add a meaningless effort parameter to the comparison.
