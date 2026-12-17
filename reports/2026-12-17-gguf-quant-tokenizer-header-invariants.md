# Tokenizer and template checks across six installed GGUFs

The three Qwen3.5 0.8B quants store the same **eight tokenizer fields**,
including the vocabulary, merges, special-token policy and chat template.
The three Bonsai 2.5 27B packings likewise store the same **ten tokenizer
fields** within their family. Tensor names and shapes match within each
family, and the stored tensor types differ across the variants. The check
compares byte hashes of individual encoded fields, so field ordering,
display names and other packaging metadata do not obscure the comparison.

| Family | Installed variants | Tokenizer fields that differ | Exact tensor names and shapes |
|---|---|---:|---|
| Qwen3.5 0.8B | Q4_K_M, Q6_K, Q8_0 | 0 of 8 | Matches across 320 tensors |
| Ternary Bonsai 2.5 27B | PTQ1_0, PQ2_0, Q2_0 | 0 of 10 | Matches across 851 tensors |

For the pending Qwen Hindi filename comparison, the three files supply the
same stored tokenizer and chat template. Keep the runtime, template
arguments, sampler and submitted message fixed, then verify the rendered
request in each native run. Apply the same control to Bonsai. Application
template overrides, reasoning settings and drafting can still change the
effective input or result.

This read used bounded headers and checked all six installed file lengths.
The three Bonsai headers also matched the prior pinned 16 MiB prefixes.
The full-weight hashes come from the earlier artifact evidence. This check
used metadata and the pinned prefixes, and issued zero inference requests.

```powershell
python -B scripts/gguf_metadata.py PATH_TO_MODEL.gguf --include-tokenizer-fingerprints --output metadata.json
```

[Six field-by-field records](2026-12-17-gguf-quant-tokenizer-header-invariants.json) ·
[Native Qwen literal baseline](2026-12-17-qwen35-0p8b-hindi-path-copy.md) ·
[Bonsai packing evidence](2026-12-17-bonsai-prism-three-packing.md)
