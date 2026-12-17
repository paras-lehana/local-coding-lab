# LFM3 QAD follows the cued instruction route and proposes an unnecessary edit

LFM3 1.7B QAD Q4_0 read **both linked instructions before the current
policy** in the normal Continue Agent workbench after receiving an explicit
workspace-relative path instruction. It read four exact file bodies. The
script already implemented the current policy. The model proposed an
unnecessary rewrite in request six. The operator rejected it, verified the
original bytes and closed the owned editor and native Job. There was no
completed visible answer or saved change.

| Package and prompt | First completed tool turn | What the verified workflow reached |
|---|---:|---|
| Stock Q4_K_M, original | 19.45 s | Rooted `/AGENTS.md` refused before execution. [Stock original](2026-12-17-lfm3-lantern-rooted-read-live-continue.json) |
| Stock Q4_K_M, relative-path cue | 21.84 s | The same rooted `/AGENTS.md` request was refused. [Stock cue](2026-12-17-lfm3-lantern-relative-cue-live-continue.json) |
| QAD Q4_0, original | 31.70 s | Rooted `/workspace/.claude/CLAUDE.md` refused before execution. [QAD original](2026-12-17-lfm3-qad-lantern-rooted-read-live-continue.json) |
| QAD Q4_0, relative-path cue | 31.13 s | Verified both linked instructions, the script and the current policy. The operator rejected the later edit proposal. [QAD cue](2026-12-17-lfm3-qad-lantern-relative-cue-live-continue.json) |

Within each prompt pair, the initial request matched across model packages
except for its model alias. The native profiles shared the 4K CPU slot,
F16 KV, 1.25 GiB working-set ceiling, 128-token reasoning budget and
1,024-token output cap. The cued workbench's six successful requests took
217.95 seconds from the first dispatch to the edit proposal. The read-route
rubric passed. The save and final-answer rubrics remain distinct and this
run earned neither. No candidate code was executed.

The package and prompt interaction matters. QAD with explicit relative
paths is ready for a targeted recovery or omission comparison. The stock
package failed at the first-path check under both prompts. The QAD edit
proposal also shows that a verified instruction route alone is insufficient
for unattended edits. [Canonical adoption](2026-12-17-lfm3-qad-lantern-live-continue-adoption.json)
