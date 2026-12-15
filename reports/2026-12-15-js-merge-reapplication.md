# JavaScript settings merges across successive overrides

The canonical table now exposes both the full application score and the
number of observed verdicts. Each result uses its original deployment and
retains the frozen score. The 1,868 unrelated configurations show
`not-tried`. [Tables](2026-12-15-experiment-tables-js-reapplication-v1/index.md)
· [Exact archive-to-ledger bindings](2026-12-15-js-merge-reapplication-adoption.json)

**15 December 2026.** Qwen4 35B Q4 was the only archived deployment to
pass all six additional checks on ordinary JSON settings. Qwen3.5 9B Q4
with a 1,024-token reasoning cap and Qwen3 4B Thinking Q6 with a
512-token cap each passed **4/6**. The two Phi-4-mini Q4 replies that
had passed **7/8** on the frozen fixture passed **3/6** apiece here.
Qwen4's original answer used a Markdown fence and failed source-only delivery.
The results measure the archived implementations under their recorded settings. [Original frozen results](2026-12-13-archived-javascript-deep-merge.md)
· [Exact application-check results](2026-12-15-js-merge-reapplication.json)

The cases cover three settings layers, idempotent reapplication, independent
nested results, falsy values, Unicode key spelling, and a deep configuration
with 128 sibling settings. Only **5 of 36** fully observed replies passed the
independent-consumer check. The authored complete merge passed **6/6** and the
shallow control passed **0/6**. Each of the 37 native requests, replies and
source extracts matched its archive hash. These post-review checks leave the
original eight-check scores in place.
[New fixture](../benchmarks/checks/coding-v1/merge_reapplication.js)

| Check | Passes | Failures | Guest interruptions | Guest errors |
|---|---:|---:|---:|---:|
| Successive settings overlays | 10 | 26 | 0 | 1 |
| Reapplying an overlay yields a fresh result | 11 | 25 | 0 | 1 |
| Independent consumers of nested defaults and patches | 5 | 31 | 0 | 1 |
| Falsy scalars are explicit replacements | 10 | 26 | 0 | 1 |
| Unicode settings keys keep distinct spellings | 22 | 14 | 0 | 1 |
| Deep settings with a wide unchanged branch | 2 | 30 | 4 | 1 |

Two distinct source files explain all four deep-case interruptions. The
Qwen3.5 9B Q4 cap-512 answer and the byte-identical Qwen3.5 4B Q6 answer
from three deployments recursively merge the same shared child in both
key loops. On an overlapping single-child chain, both implementations
returned the right result at depths 8 and 14 and hit the 800 ms guest
limit at 20 and 26. Qwen4 and the authored reference passed all four
depths. The interrupted checks retain an unscored disposition.
[Depth ladder and source groups](2026-12-15-js-merge-reapplication.json)

The initial grouped adapter aborted during QuickJS cleanup. The selected
replay ran each check synchronously in a fresh bounded guest, preserving
all 222 model-case outcomes. Thirty-two deployments have complete scores.
Four have one unscored interruption each. The Qwen3 0.6B Q8 deployment's
six guest errors retain an unscored result. Its source review found a
recursive call with the original arguments. The published bridge reproduced
24 outcome records byte for byte on two archived deployments and the two
authored controls.
[QuickJS runner](../experiments/coding/merge_reapplication_quickjs.cjs)

## All observed deployments

| Deployment | Original frozen merge | New application checks | Unscored groups |
|---|---:|---:|---:|
| Dhir 2B Q4 CPU | 3/8 | 0/6 | 0 |
| Dhir 2B Q4 GPU | 3/8 | 0/6 | 0 |
| Dhir 2B Q8 CPU | 2/8 | 1/6 | 0 |
| Dhir 5B Q4 CPU | 3/8 | 0/6 | 0 |
| Dhir 2B Q4 stock repack | 3/8 | 0/6 | 0 |
| Dhir 2B Q4 no repack | 2/8 | 1/6 | 0 |
| Qwen3.5 9B Q4 initial | 4/8 | 1/6 | 0 |
| Qwen3.5 9B Q4 CPU16K off | 4/8 | 1/6 | 0 |
| Qwen3.5 9B Q4 CPU16K cap 512 | 4/8 | 0/5 observed | 1 |
| Qwen3.5 9B Q4 CPU16K cap 1024 | 5/8 | 4/6 | 0 |
| LFM2.5 1.2B Q6 CPU | 0/8 | 0/6 | 0 |
| Qwen3 8B Q4 CPU16K | 3/8 | 0/6 | 0 |
| Qwen3 8B Q4 GPU37 initial | 4/8 | 3/6 | 0 |
| Qwen3 8B Q4 GPU37 tail-eight | 4/8 | 3/6 | 0 |
| Phi-4-mini Q6 CPU initial | 4/8 | 1/6 | 0 |
| Phi-4-mini Q6 CPU follow-up | 4/8 | 1/6 | 0 |
| Phi-4-mini Q4 GPU33 | 7/8 | 3/6 | 0 |
| Phi-4-mini Q4 CPU | 7/8 | 3/6 | 0 |
| Phi-4-mini Q8 CPU | 1/8 | 1/6 | 0 |
| Qwen2.5-Coder 7B Q4 GPU5 | 3/8 | 2/6 | 0 |
| Qwen3 0.6B Q8 CPU16K | 0/8 | Unscored | 6 |
| Qwen3 1.7B Q6 GPU16K off | 1/8 | 0/6 | 0 |
| Qwen3 1.7B Q6 GPU16K cap 512 | 2/8 | 2/6 | 0 |
| Qwen3 4B Instruct 2507 Q6 | 3/8 | 0/6 | 0 |
| Qwen3 4B Thinking 2507 Q6 cap 512 | 5/8 | 4/6 | 0 |
| Qwen3.5 2B Q6 | 2/8 | 0/6 | 0 |
| Qwen3.5 2B Q8 12K | 3/8 | 0/6 | 0 |
| Qwen3.5 4B Q6 CPU4K initial | 4/8 | 4/5 observed | 1 |
| Qwen3.5 4B Q6 CPU4K full twelve | 4/8 | 4/5 observed | 1 |
| Qwen3.5 4B Q6 CPU4K cap 512 | 3/8 | 2/6 | 0 |
| Qwen3.5 4B Q6 GPU2 | 4/8 | 4/5 observed | 1 |
| Qwen3.5 4B Q6 GPU33 qualification | 4/8 | 2/6 | 0 |
| Qwen3.5 4B Q6 GPU33 full twelve | 4/8 | 2/6 | 0 |
| Gemma 3 4B QAT Q4_0 CPU | 3/8 | 2/6 | 0 |
| Gemma 3 4B QAT Q4_0 GPU35 | 4/8 | 3/6 | 0 |
| Qwen4 35B Q4 capped CPU | 8/8 | 6/6 | 0 |
| Qwen2.5-Coder 14B Q4 CPU | 3/8 | 0/6 | 0 |

## Windows admission

A separate observer checked for a safe working-set reclaim window on the two
verified idle lab controllers. It recorded 323 samples and peaked at
4.328 GiB available RAM, below the 4.65 GiB intervention band. It did not
reach either controller's trim call. The Qwen3 Q4 event window later closed
after 586 samples with zero launches. It peaked at 4.744 GiB available RAM
against 4.75 GiB required. The existing Q8 event profile is next in the compact
lane and retains its 4.4375 GiB RAM and 13 GiB commit entry requirements.
HotRod keeps its weighted priority. The JavaScript replay generated zero model
requests. [Exact admission and cleanup evidence](2026-12-15-js-merge-reapplication.json)

A separate standalone Q8 reservation verifies that both earlier observers
have closed without loading a model before it can launch. It uses the
original CPU profile at 4.25 GiB available RAM and 2.25 GiB available commit.
The borrowed window still requires 13 GiB commit. The standalone profile
previously ran a native greeting with available commit between 3.13 and
3.50 GiB under higher free RAM. The event coding run still needs its own
admission and completed reply. [Standalone profile evidence](2026-12-04-qwen3-06b-q8-cpu-subset-hi.json)
