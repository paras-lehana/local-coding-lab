# When Continue picks up changed workspace rules

**Reloading the isolated Windows VS Code window delivered the new
automatic rules in both tests. Starting a new Continue chat alone
kept the previous rules.** The reload also started with no prior
exchange in our two requests. Save your work before reloading.
For an active conversation, explicitly read the changed sources
and confirm the returned revision before editing. An automatic
message with an earlier rule may still be present.

## What we changed

We used five independent Windows VS Code 1.149.0 profiles with
Continue 2.0.0, Agent mode, automatic titles disabled, a 131,072
token slot and a 1,024 token answer allowance. In each workspace
we generated the six files from the [previous test](2026-12-18-continue-linked-rules.md#automatic-instructions-in-a-new-chat).
Each file carried a unique revision. We replaced all six files on
disk outside the editor after the first exchange. The editor
then received the same neutral follow-up in every profile.

| Action after the edit | Seconds to readiness check | Previous exchange in request | Rules in system message | Estimated input tokens |
|---|---:|---|---|---:|
| Continue in the existing chat | 33.422 | Yes | Both old | 887 |
| Continue → New Session | 27.296 | No | Both old | 851 |
| Developer → Reload Window | 29.734 | No | Both new | 849 |
| Reload Window, then New Session | 37.938 | No | Both new | 849 |
| New Session with a longer wait | 67.297 | No | Both old | 851 |

The first four cases formed a two-by-two comparison. The fifth
was added after the initial new chat and reload results to test
whether a longer delay alone would suffice. It changed only the
minimum wait from 25 to 65 seconds in the new-chat controller.
Times are from the saved file digest to the last readiness check
before submission. They include automation work. No inference ran.

On all five openings only root `AGENTS.md` and
`.continue/rules/lantern.md` were embedded automatically. No request
contained markers from `AGENT.md`, `CLAUDE.md`, `.claude/CLAUDE.md`
or `.github/copilot-instructions.md`. No tool supplied content.
The five opening requests produced identical 854-token Qwen4 input
vectors under the [offline renderer](../scripts/measure_qwen4_request.py).
The two reload follow-ups matched. The two new-session controls
without reload matched each other. The prior exchange was absent
in both pairs. Removing chat history alone was insufficient.

## Repeat the test

1. Choose a disposable single-root workspace and a local test
   endpoint. Create all six text files using the
   [public marker recipe](../scripts/verify_continue_routes.py)
   with `origin_files("all", False)`. Keep real projects and
   credentials out of the recording. Start a fresh profile for
   each row.
2. Ask “Identify the applicable project rules for this workspace.
   Use only the instructions already supplied with this request.”
   Return a fixed text acknowledgement. Verify the two original
   markers in the serialized system message.
3. Replace all six files with `origin_files("all", True)`. Verify
   the saved bytes. Wait at least 4.5 seconds before the selected
   action. On reload, verify a new page time origin in the same
   owned editor and recheck the selected model and empty draft.
4. After the indicated minimum wait, ask “Check which project rules
   apply now. Use only the instructions already supplied with this
   request.” Inspect each system message, the prior user and
   assistant turns, and the actually displayed answer. Verify that
   the final working files match the edited set and the test window
   and endpoint have closed.
5. Compare the [redacted results](2026-12-18-continue-instruction-refresh.json).
   They include both file digest sets, each request digest, actual
   message roles, rule origins, continuity and estimated token counts.
   The raw requests and browser profiles stay private.

## Limits and next test

These ten requests used scripted responses over loopback. None
invoked a model. Opening a new chat removed the earlier exchange
from the submitted conversation. We did not check the history
sidebar for persistent copies. The observations concern external
file edits in this installed version. Test an editor-originated
save, a targeted extension refresh, multi-root workspaces, Copilot
and Remote SSH independently. Avoid making reloading a normal
prerequisite until those less disruptive options are checked.
