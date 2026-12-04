# Phi-4-mini Instruct: next independent coding candidate

4 December 2026. M47 is planned, not response-observed. The current campaign
remains27 observed trained identities out of52; no expanded checklist is complete.

## Why this candidate

The small LFM control has failed actual source use and all twelve separately
reviewed coding diagnostics. Phi tests independent3.8B dense training with an emphasis on reasoning
and instruction following. It is a coding hypothesis, not a measured improvement.
Q6 is the first precision condition because an immutable artifact is already
pinned and its3.16GB size allows storage rotation without another large duplicate.
Higher weight precision does not guarantee correct code.

Microsoft advertises128K context, function calling and reasoning, with Python
forming most coding training data. Its card warns about limited factual recall,
non-English performance and drift in long conversations. Hindi is outside its
listed language set. Text inference is distinct from the separately released
multimodal and reasoning checkpoints. These are publisher claims and limits,
not local scores. [Pinned model card](https://huggingface.co/microsoft/Phi-4-mini-instruct/blob/cfbefacb99257ffa30c83adab238a50856ac3083/README.md).

## Exact acquisition and loader questions

| Item | Pinned source or required check |
|---|---|
| Trained checkpoint | `microsoft/Phi-4-mini-instruct` at`cfbefacb99257ffa30c83adab238a50856ac3083`; MIT license bytes retained |
| Quant source | [Unsloth immutable GGUF revision](https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF/tree/78eb92a46fc37e6b524df991ed9aca9bc6aa7b80) |
| First artifact | `Phi-4-mini-instruct-Q6_K.gguf`,3,155,622,880bytes |
| Full expected SHA256 | `72b8446a3db55617950bef48d296659050867cca41bd7a7be4622010c9589400` |
| Primary bytes captured | README/config/generation/tokenizer/license and exact GGUF LFS pointer; standalone Jinja404, embedded tokenizer template extracted |
| Conversion provenance | Quantizer's exact conversion-input revision remains unverified |
| Config geometry | phi3;32blocks,3072embedding,8192FFN,24query/8KVheads,128head width,0.75partial RoPE, tied embeddings |
| RoPE/context | Config131072; original4096;48long/short factors. Configured capacity will not be reported as tested retention |
| Loader caveat | The pinned runtime disables positive Phi sliding-window metadata. Check the actual GGUF and retain its warning; config has262144 |
| Tool protocol | Publisher template expects serialized tools in the system message. Verify actual GGUF/template/parser capabilities and normalized history before claiming OpenAI-compatible round trips |
| Thinking | Standard Instruct identity; no trained `ultra` selector established. Mini-reasoning is another checkpoint |

The whole config, generation config, tokenizer template and license were read,
along with the model card and pinned runtime's complete`src/models/phi3.cpp`.
Primary source bytes and hashes remain under ignored
`local-data/2026-12-03-autonomous/phi47-primary-metadata-root-ad-a/`.

## Execution checklist

1. Preserve Qwen9 Q4; retire only the untested Q5 duplicate after its explicit
   nine-area storage disposition and exact full-hash dry/apply receipts. The
   [retirement record](../../../reports/2026-12-04-qwen35-9b-q5-artifact-retirement.json)
   does not complete the deferred Q5 precision test.
2. Check physical-E free space against12GiB reserve plus the full artifact and
   downloader staging. Download one `.part`, verify full bytes/SHA, then rename.
   No remote Python or model repository code executes.
3. Extract and review its own complete GGUF header/tensor geometry, EOF spans,
   types, tokenizer, embedded template and RoPE factors. Do not borrow a Qwen
   graph contract. Check optional/tied output and fused QKV/FFN against Phi loader.
4. Independently budget context/KV/weights/compute and Windows commit. Source
   geometry predicts16K f16 KV2GiB or q8 about1.0625GiB before padding. These are
   attention capacities, not private-memory or physical-residency measurements.
   Try GPU placement when freshly admitted; any smaller CPU/context fallback
   needs its own named budget/profile and cannot lower an existing gate.
5. Verify native greetings, roles/BOS/end markers, actual slot, template/tool
   history, owned modules and clean stop. Then run actual six-file routing,
   cold/reuse/edit/omission, literal Hindi/identifiers and all12 frozen coding
   questions with original source review and isolated behavior grading.
6. Budget the normal VS Code frontend early. Observe selected endpoint/model,
   real file returns, plan, edit and same-chat freshness when admitted. A
   frontend-only launch or API response earns none of those model-quality cells.
7. Compare one useful placement/KV/sampling arm, then a precision contrast only
   if warranted. Preserve every rejection/truncation and measured defect. Add
   report/table/index/coverage records before exact rotation; no invented scores.

## Acquired artifact and own header, before inference

The exact3,155,622,880B Q6 download completes and the maintained downloader
verifies SHA256 `72b8446a3db55617950bef48d296659050867cca41bd7a7be4622010c9589400`
before atomic rename. Physical-E free space afterward is16,134,967,296B, above
the12GiB reserve. Acquisition preserves Qwen9 Q4 and owner apps; no repository
model code executes. This is not a response-observed model or quality result.

Root reads the complete own196-tensor inventory:32blocks with fused QKV and
fused FFN, tied output with no separately stored output tensor, plus two48-value
F32 RoPE tensors. Header ends at8,239,330B; tensor data starts8,250,976B and its
exact spans reach EOF. Frozen header SHA is
`10125198dce61629f429b6789e34d11893e943e51e4addd91116213902e1ea66`;
embedded Jinja SHA is
`46bcd040271c497ee454c7ff577615abf2853ba2971b472e417468ac2bf47f52`.
This is an allocation forecast, not a loaded-memory measurement.

Selected actual vocabulary markers are endoftext199999, assistant200019,
end200020, user200021 and system200022. GGUF primary EOS is200020 and padding
200029, whereas the captured publisher config uses199999. Native checks must
follow this artifact and preserve that metadata difference. No automatic BOS
or EOS is requested. The GGUF template differs from the publisher template's
non-generation branch; neither structured tool history nor normal editor
compatibility is qualified yet. The retained loader disables its positive
sliding-window metadata with an explicit warning; budget full attention.

The first separately bounded proposal is CPU4K/q8 KV272MiB,2GiB process and
whole-Job commit caps, RAM8GiB/commit4.5GiB/freeGPU2048MiB admission, hardWS4.5GiB
plus3.5GiB reserve. Stops remain2.5GiB RAM/1GiB commit/400MiB VRAM/84°C. Eleven
source controls pass in0.110s; the own-header successor still needs validation.
4K is a protocol qualification, not a substitute for instruction-heavy context.
16K, GPU33, larger contexts and precision contrasts retain their own admission
and quality requirements. LFM's nine-area report dispositions are recorded;
its normal editor backend failure carries no quality score.
