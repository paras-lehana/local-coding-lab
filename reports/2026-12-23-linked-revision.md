# When a linked rule changes, which version reaches the model?

**Continue sent the revised text on all eight explicit rereads.** It
also kept the old instruction in all eight final requests from the
retained chats. A fresh chat plus the same explicit reads removed the
old instruction from all eight corresponding requests. Saving and
rereading worked. The question of which instruction the model follows
still needs generation and a checked edit.

## Experiment

Reviewed four isolated Continue 2.0.0 profiles in VS Code 1.149.0
captured on 18 December. Crossed a valid or withdrawn policy with
one changed link, either `.github/copilot-instructions.md` or
`.claude/CLAUDE.md`. The root `AGENTS.md` stayed unchanged. The
fixture kept the old policy target on disk when the index withdrew
it. A similar filename remained as a decoy.

1. Ask about the index and start a new conversation.
2. Request both linked files and the saved index. Read the linked
   policy only when active. The initial instruction names attempt 1.
3. Change exactly one linked document on disk to require attempt 3.
   Repeat the question, then request only the current index.
4. Start another new conversation and repeat those last two questions.
   Neither prompt disclosed the revision identifiers.

The scripted loopback provider requested predetermined reads and
returned completion markers. The extension performed real reads.
The client supplied an 8,192-token output allowance against a configured
16,384-token context. These runs were never model-generated answers.

## Evidence

| Index | Changed file | Requests | Current tool returns | Last retained input | Last fresh input |
|---|---|---:|---:|---:|---:|
| Withdrawn | Copilot | 18 | 12/12 | 1,714 | 1,337 |
| Active | Claude | 21 | 15/15 | 1,878 | 1,420 |
| Active | Copilot | 21 | 15/15 | 1,878 | 1,420 |
| Withdrawn | Claude | 18 | 12/12 | 1,714 | 1,337 |

All four sessions recorded both conversation resets, the expected
seven-file manifests, 24 visible final markers and clean closure. The
[private capture checker](../scripts/check_linked_revision.py) matched
all 78 requests to their saved hashes, ordered tool arguments, request
IDs, question histories and exact returned file bodies. The eight
post-change direct reads belong to four retained and four fresh chats.
The 16 final requests include the later index-only follow-ups.

| Final request | Retained, active | New, active | Retained, withdrawn | New, withdrawn |
|---|---:|---:|---:|---:|
| Explicit rereads | 1,771 | 1,313 | 1,609 | 1,232 |
| Index follow-up | 1,878 | 1,420 | 1,714 | 1,337 |
| Superseded body present | Both | Neither | Both | Neither |
| Revised body present | Both | Both | Both | Both |

The 377 or 458 tokens saved include prior questions, tool calls and
replies. These deltas cannot be assigned to one obsolete sentence.
The largest retained request needs 10,070 tokens including reply
space. The [Qwen4 builds](2026-12-23-qwen4-nvfp4.md) gave the same
counts for each request. Larger context alone would preserve the
contradiction.

**Practical instruction for a clean session**

> Start at AGENTS.md. Open both linked instructions and the current
> index from disk. If the index names an active policy, open it.
> Identify the authoritative revision and cite the exact paths before
> editing. If the policy has been withdrawn, follow the root fallback.

For a new session, also restate the task and any constraints that
remain valid. The next model trial must choose the revised attempt for
an active policy, return `NO_CURRENT_RULE` on withdrawal, avoid decoys
and leave prohibited files unchanged. Grade the saved file independently.

[Fixture and questions](../scripts/linked_revision.py) ·
[Sanitized timelines and counts](2026-12-23-qwen4-nvfp4.json) ·
[Previous Undo study](2026-12-18-undo-recovery.md) ·
[Verification](../scripts/verify_qwen4_release.py)
