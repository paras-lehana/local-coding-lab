# LFM3 QAD four-source Python and output framing

A valid source envelope made the completion much shorter. It also led the
model to copy the buggy source instead of fixing it. All arms used CPU
b13016, 4K f16 RAM KV, seed 73 at temperature 0 and a verified 128-token
reasoning limit. The same four sources were delivered. The first schema
request preserved the original 499-token render. The cue added 49 tokens.

| Configuration | Input / output | Wall | Outcome |
|---|---:|---:|---|
| Plain 2,048 cap | 499 / 2,048 | 202.61 s | Length finish, unchanged extracted code passed 6/6 |
| Exact request plus JSON source schema | 499 / 233 | 24.85 s | Natural stop, exact JSON, Python load raised `NameError` |
| Same schema plus before-state cue | 548 / 233 | 24.00 s | Byte-identical reply, same `NameError` |

The `source` string in both schema arms began with the literal path
`src/config_loader.py`. The remainder matched the original buggy file
without its last newline. Python parsed the leading line as an expression
and raised `NameError` when loading the code. The unchanged module never
reached the six behavior groups. The sandbox reference passed 6/6 and the
known buggy source passed 0/6. Format conformance and executable changes
are therefore reported separately. The good code in the plain arm is a
closed draft from an incomplete whole reply.

[Original structured native receipt](2026-12-16-lfm3-qad-four-source-schema-native.json)
? [Before-state cue and exact isolated load error](2026-12-16-lfm3-qad-four-source-schema-cue-native.json)
? [Plain output-cap pair](2026-12-16-lfm3-qad-attachment-implementation.md)
? [Ledger adoption](2026-12-16-lfm3-qad-four-source-schema-adoption.json)
