# LFM3 QAD reads the replacement policy and saves invalid Python

The QAD checkpoint followed the missing-policy route in an ordinary
Continue Agent session. It received the exact two linked instruction files,
the missing primary's error, then the index and the replacement policy.
Both accepted saves failed Python syntax. The code in the first Apply
response passed all five frozen behavior groups when tested separately.

| Evidence | Result |
|---|---|
| Delivered instructions | `AGENTS.md` attached. Five exact tool returns, including both linked rules and the replacement. The original policy error preceded the fallback. |
| First accepted edit | The separate Apply request sent thinking enabled. Its visible response contained a complete Python file. The 75-byte saved file was an exact prefix of `reasoning_content` and failed syntax at line 1. |
| Second accepted edit | The Agent's next edit contained literal backslashes before Python quotes. The saved file matched that argument after stripping trailing whitespace and failed syntax at line 2. |
| Terminal reply | The UI received 769 visible characters and a `stop` after 912.50 seconds. The model said the update was complete and omitted the authoritative file citation. Its request had zero user messages. The strict original-prompt trace ends at request 7. |
| Isolated grade | 5/5 on the Python block extracted from the first Apply response. Both saved files failed to load, so their behavior groups remain unscored. |
| Omitted policy control | QAD read both linked instructions, received the exact primary error, read the fallback index and reread `AGENTS.md`. It proposed editing `src/retry.py` despite the rule withdrawal. The operator rejected the change, the file bytes stayed intact and Continue ended without `NO_CURRENT_RULE`. The seventh reply arrived after 241.57 seconds. |

The one-slot CPU preset used QAD Q4_0 weights, a 4,096-token context,
F16 K/V, a 128-token reasoning budget and a 1,024-token reply allowance.
The initial request was byte-identical to the previous cued worktree.
Peak native working set was 1.152 GiB. The model received the updated rule
before the request lost the user turn. The owned Job emptied and tracked
Windows records stayed unchanged.

There are two independent issues. The first save used reasoning text from
an Apply call that sent thinking enabled even though the installed Continue
2.0.0 Apply implementation requests `reasoning: false`. The configured
extra request fields set `chat_template_kwargs.enable_thinking` to `true`
in the actual wire body. The second save carried escaped quotes from the
model's own structured edit. Test a dedicated `apply` role with thinking
disabled on the same proposed change. Check that the Apply request contains
the intended setting and that the accepted file passes syntax and all five
groups. Keep the Agent's reasoning settings fixed for that comparison.
[Continue Apply role documentation](https://docs.continue.dev/customize/model-roles/apply)

[Recovery wire evidence](2026-12-17-lfm3-qad-lantern-relative-cue-recovered-live-continue.json) ·
[Omission wire evidence](2026-12-17-lfm3-qad-lantern-relative-cue-omitted-live-continue.json) ·
[Exact-save and WASI diagnostic](2026-12-17-lfm3-qad-lantern-apply-diagnostic.json) ·
[Ledger adoption](2026-12-17-lfm3-qad-lantern-cued-recovery-omission-adoption.json)
