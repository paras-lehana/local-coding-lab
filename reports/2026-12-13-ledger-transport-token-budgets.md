# How much context does ledger formatting consume?

The original ledger holds 120 records across 242 physical lines. Three archived
GLM-4.7-Flash runs confused the last displayed line number with a record number.
Kimi Linear received the ledger twice and gave a wrong count without a recorded
explanation. This tokenizer comparison measures the cost of removing the line
numbers or blank separators while retaining all 120 records and three authoritative
source markers. [Original count analysis](2026-12-13-ledger-record-count-line-number-ablation.json)

| Archived profile | Original numbered | Original plain | Compact numbered | Compact plain | Saving with original plain | Saving with compact plain |
|---|---:|---:|---:|---:|---:|---:|
| GLM-4.7-Flash Q4, q8 KV | 9,126 | 8,503 | 8,630 | 8,384 | 623 | 742 |
| GLM-4.7-Flash Q4, f16 KV | 9,116 | 8,493 | 8,620 | 8,374 | 623 | 742 |
| GLM-4.7-Flash Q5, q8 KV | 9,209 | 8,586 | 8,713 | 8,467 | 623 | 742 |
| GLM-4.7-Flash Q6, q8 KV | 9,203 | 8,580 | 8,707 | 8,461 | 623 | 742 |
| Kimi Linear Q4, f16 KV | 17,060 | 15,854 | 16,108 | 15,616 | 1,206 | 1,444 |
| Qwen3-Coder-30B Q4, q8 KV | 9,805 | 8,826 | 9,091 | 8,707 | 979 | 1,098 |

All six original rendered token counts match their archived native usage. All
four arms for each profile have the same rendered bytes outside the replaced
ledger returns. Kimi still receives two copies in each arm. All 24 prompts fit
in their 32,768-token slot with the original 8,192-token output allowance. The
smallest headroom is Kimi's numbered original at 7,516 tokens. Compact plain
raises it to 8,960. [Exact counts, asset pins and hashes](2026-12-13-ledger-transport-token-budgets.json)

The renderer used the embedded GGUF chat template and the local llama.cpp
b13016 vocabulary-only CLI. Five pinned HTTP range requests consumed 60 MiB of
transfer. A tensor-free GGUF rebuilt from each exact metadata block allowed the
CLI to read the vocabularies without model weights or a running server. Count
agreement calibrates this tokenizer replay against the archived request. The
variants have no native model replies, runtime-memory reading or answer scores.

The four Kimi duplicate controls retained the later full ledger and replaced only
the earlier identical tool body with a short reference. Numbered original input
fell from 17,060 to **8,907 tokens**, saving 8,153. The plain original fell from
15,854 to **8,304**. Compact plain with one full copy took **8,185**, leaving
only seven tokens in a 16K slot after reserving 8,192 for output. Keep the 32K
slot for a clean inference comparison. The changed tool body is a separate
factor from formatting. Avoid reusing the reference when source bytes differ.

Run original numbered and original plain first on the same restored profile.
Original plain isolates line numbering while keeping whitespace and source order.
Grade the logical count, facts, source inventory, time to first visible text and
final delivery. Test compact variants next, then repeat the most accurate
transport through the second turn with a changed fact. A configured KV arena
may reserve the same amount on every run even when the prompt takes fewer slots.
