# Official Sarvam 30B Q4 on the Windows RTX 3080

**Follow-up.** Both pinned CPU vocabularies preserved the Hindi path
as five tokens. The English version has the same length. In the Windows
file replay, the translated path opened an existing decoy.
[Tokenizer evidence and the four next tool cases](2026-12-17-sarvam30-native-tokenizer-and-literal-routing.md)

The official Q4_K_M pack completed all five requests. It returned exact
`READY` with either requested thinking mode. Every Hindi request still
translated `logs/आज.txt` to `logs/today.txt`, including the run with a
512-token allowance. For instruction-heavy coding, literal path handling
remains a failure on these fixtures. [Exact output, launch and resource evidence](2026-12-17-sarvam30-official-q4-literals-native.json)

| Matched request | Community IQ2_M | Official Q4_K_M |
|---|---|---|
| English, thinking off, cap 32 | `READY.`, 9.94 s | `READY`, 47.42 s |
| English, thinking on, cap 32 | `READY`, 8.22 s | `READY`, 44.19 s |
| Hindi path, thinking off, cap 32 | `logs/today.txt`, 10.78 s | `logs/today.txt`, 53.80 s |
| Hindi path, thinking on, cap 32 | `logs/today.txt`, 9.77 s | `logs/today.txt`, 53.25 s |
| Hindi path, thinking on, output 512, no reasoning cap | `logs/today.txt`, 63.08 s | `logs/today.txt`, 424.61 s |

The 512-token arm consumed **395 output tokens**, with first visible text
at **418.80 seconds**. Each capped request showed actual native budget
activation and forced exit from reasoning. Identical rendered prompts and
sampling isolate the request side. The publisher Q4 pack, community IQ2
pack and resident ceilings differ, so the pair measures the tested
deployments. The Q4 profile used **2.0 GiB** resident versus **3.5 GiB**
in the IQ2 comparator. [Original IQ2 results](2026-12-12-sarvam30-budget32-hindi512-closed.json)

All six Q4 shards matched their publisher SHA-256 values. The pack takes
**18.23 GiB** on disk. The single 2K slot allocated **38 MiB** of CPU F16
KV, the same amount measured for the earlier IQ2 run at 2K. The Q4 scope
sampled at least **5.09 GiB** available RAM and **11.91 GiB** available
commit. Its peak process-private memory was **0.20 GiB**. The mapped
weights, physical residency, private memory and attention KV are separate
measurements. The owned Job closed with unchanged monitored Windows events.
[Exact artifact rotation](2026-12-17-sarvam30-official-q4-bolt74-rotation.json) ·
[Five paired matrix rows](2026-12-17-experiment-tables-sarvam30-official-q4-literals-v1/index.md)

The [lower-residency coding and Hindi run](2026-12-17-sarvam30-official-q4-code-ws125.md)
reached the coding deadline and translated both protected paths. Test
an actual file read next with the English alternative present.
Test F16 and quantized KV on the same artifact and prompt before extending
the context. These literal controls establish no saved-editor result.
[Model checklist and planned controls](../docs/model-research/2026-12-11/sarvam-30b-iq2-m-indic.md)
