# LFM3 QAD on the four frozen Continue attachments

LFM3-1.7B QAD Q4_0 used all 1,024 output tokens without producing a
visible answer at its default reasoning setting. Setting the native
reasoning budget to 128 tokens yielded a complete answer and improved
the time to usable output. The answer scored **4/6 review items** and
ran over the 250-word limit. It contradicted itself on falsy overrides
and left the Claude router out of its inventory.

| Native reasoning budget | Input | Output | First visible text | Whole request | Complete quality review |
|---|---:|---:|---:|---:|---|
| Default | 507 | 1,024 | No visible text | 75.12 s | Output cap |
| 128 | 507 | 747 | 17.19 s | 55.74 s | 4/6 items, 378 whitespace-delimited words |
| 256 | 507 | 847 | 24.33 s | 62.08 s | 3/6 items, 316 whitespace-delimited words |

The complete answer picked the active and superseded rules, explained
why unknown override keys disappear, identified mutation of the nested
default and proposed both value and mutation checks. It first said a
falsy assignment still happened and later correctly described the
branch skipping it. The response cited the source code, active rule
and merge contract. The exact four attachments also included
`.claude/CLAUDE.md`.

At 256 thinking tokens the reply correctly identified shared nested
data and relevant test cases. It incorrectly said falsy overrides
were assigned and contradicted itself on whether the loop adds new
keys. The source inventory again omitted the Claude router.
[Verified 256-token native settings](2026-12-16-lfm3-qad-continue-read-only-thinking256-native.json)
· [Original response and rubric](2026-12-16-lfm3-qad-continue-read-only-thinking256-audit.json)
· [Ledger adoption](2026-12-16-lfm3-qad-continue-read-only-thinking256-adoption.json)

All three measured requests used the same QAD weights, CPU runtime, 4K slot,
1,024-token output allowance, 1,200-second request deadline and
four supplied sources. The rendered prompt and token IDs matched.
The server log confirmed a forced end to reasoning in the 128-token
and the 256-token arm. All three streams matched their recorded terminal
usage and replies. All owned Jobs closed empty with unchanged Windows
event snapshots.

The first start was rejected before any native request because its
enclosing Job deadline was 1,330 seconds. The reviewed helper accepts
a maximum of 600 seconds or an exact 1,800-second extended Job.
The three measured launches used 1,800 seconds for the enclosing Job
and kept the original 1,200-second request deadline.

These are direct API replay results from frozen Continue attachment
bytes. They give a read-only quality comparison. Qwen4 still has the
separate 6/6 archived factual and saved-edit results, obtained with a
different editor history. A new live comparison should capture the
actual current extension request in each profile.

[Matched four-source fixture and archived editor cases](2026-12-16-continue-matched-read-only.md)
· [Default native route](2026-12-16-lfm3-qad-continue-read-only-native.json)
· [128-token native route](2026-12-16-lfm3-qad-continue-read-only-thinking128-native.json)
· [Paired stream and quality audit](2026-12-16-lfm3-qad-continue-read-only-reasoning-audit.json)
· [Ledger adoption](2026-12-16-lfm3-qad-continue-read-only-reasoning-adoption.json)
· [All configurations](2026-12-16-experiment-tables-lfm3-qad-continue-read-only-reasoning-v1/index.md)
