# Nemotron Lightning 30B Q4_0 vocabulary and prompt qualification

The pinned b13016 CPU tokenizer accepted Lightning's native GGUF
vocabulary. The test fetched and verified **12 MiB** from the official
file and built a local copy of the metadata with zero weight tensors.
Eighteen renders produced 13 distinct vectors. The largest tokenizer
child used **104.09 MiB** working set.
[Exact artifact, render and token evidence](2026-12-13-nemotron-lightning-native-vocabulary.json)

| Check | Measured outcome |
|---|---|
| Thinking on and off | Both greeting prompts used 21 tokens, with 20 shared leading tokens. Their last tokens differ. |
| Low, medium, high and xhigh | All four produced byte-identical prompts with thinking enabled on the pinned renderer. |
| Previous-turn reasoning | Keeping it used 70 tokens. Omitting it used 56 and retained the previous visible answer. This was an authored transcript. |
| Hindi path and identifier | The 116-token prompt preserved the exact Devanagari path and surrounding text in both settings. |
| Prior six-file workflow | All six verified tool returns survived the render byte-for-byte. The last prompt used 1,887 tokens in each thinking setting, leaving 1,185 tokens in a 4K slot after reserving 1,024 for the reply. |
| Edited file in the middle versus the end | Both edited requests were 11,720 tokens. The late placement raised matching prefix from 5,763 to 11,493 tokens. Full reuse would leave 227 fresh tokens after the edit. |

The tests cover the rendered thinking switch. Any runtime-specific
named effort behavior beyond that renderer remains unmeasured. The
six-file test verifies the rendered input. File selection and
grounded generation remain pending. The context comparison uses a supplied synthetic archive and
reports the maximum matching prefix, so native cache restoration and
correct revised answers still need their own run.

The official full text weight is **18.90 GB**. With the existing
download reserve it requires **30.10 GiB free on E:**.
The latest check measured **12.93 GiB**. Once storage and the exact
native launch checks pass, start with the 4K English and Hindi
literal pair, then the six-file answer with the fixed output ceiling
and separate, verified on/off starts. Compare source reads, first
visible answer, exact literals and the frozen code tasks before
increasing context.
[Official pinned GGUF and capacity calculation](2026-12-11-nemotron-lightning-q4-artifact-preflight.json)
