# Copilot project selection, revisions and a saved edit

**The local editing path worked in a single-project fixture.** After
an external change, a scripted caller used Local Agent to reread the
current policy and implementation, replace exactly one code block
and read it back. The saved file still matched after Keep and after
closing VS Code. The controller wrote the proposed patch. This is a
positive control for future model tests. It earns no model credit.

[Evidence including all tool receipts](2026-12-18-copilot-local-delivery.json) ·
[Budget and delivery results](2026-12-18-copilot-local-delivery.md) ·
[Public checks](../scripts/verify_copilot_delivery.py)

## Which files did the client send automatically?

We targeted SouthApp in two real VS Code multi-root workspaces with
the same project files in reverse folder order. Each project had a
distinct root marker, Copilot instructions, Claude router, policy
and implementation. Both harnesses selected the same local custom
endpoint type with a 131,072 slot, a 98,304 input limit and 16,384
maximum output tokens. Only the first request in each new conversation
was used to identify automatic inclusion.

| Folder order | Harness in Agent mode | Complete automatic instructions | Explicit SouthApp reads |
|---|---|---|---:|
| North first | Copilot | North only, all three | 5/5 |
| South first | Copilot | South only, all three | 5/5 |
| North first | Local | Both projects, six total | 5/5 |
| South first | Local | Both projects, six total | 5/5 |

No initial request carried the complete current policy or implementation.
Each tool received a verified absolute path under SouthApp. Copilot
used `view` and Local used `read_file`. All twenty results matched
the intended file after stripping the terminal newline. Both harnesses
ran without modifying these trees. This differs from the earlier
[Continue experiment](2026-12-18-continue-multi-root.md), where we
also tested ambiguous relative paths.

**Use a separate workspace for conflicting instructions.** Even a
correct explicit read can coexist with the wrong automatic rules.
Do not assume that naming a folder in a prompt selects its instructions.

## External changes in a single project

The first greeting included all three complete instruction files.
The fixture controller then appended one unique marker to each.
A follow-up in the same Copilot Agent chat retained the first answer
and included **zero of three new markers**. A new chat included
all three and dropped the previous exchange. This is one observed
refresh sequence, with the follow-up submitted after a 2.5 second
settling period. It does not establish a permanent stale cache.

The later Local Agent edit stayed in one conversation. Before asking
for any edit the controller had to observe both the original and
the changed rule in actual tool returns.

| Checkpoint | Verified outcome |
|---|---|
| First read | Exponential delay with a 2,000 ms cap and the original implementation. |
| External fixture change | The new rule requires a quadratic delay with a 1,800 ms cap. |
| Explicit reread | The tool returned all 201 policy bytes excluding the newline and all 399 original implementation bytes. |
| Edit | One replacement in the permitted Python file. The UI showed three added and three removed lines. |
| Read after edit | Exact revised implementation returned. The prior tool exchanges remained present. |
| Keep and close | The final file digest matched the proposed bytes. Only the five expected fixture files existed. |

The [behavior test](../tests/test_copilot_delivery.py) runs a known
synthetic implementation reconstructed from the fixture, whose digest
matches the closed editor file. It covers seven integer inputs through
an extremely large attempt, five invalid types including both booleans
and one negative input. This avoids executing code taken from arbitrary
editor output. It does not evaluate whether a model would infer the fix.

## Repeat the experiment

1. Generate `sources("pair01")` and `sources("pair02")` from the
   verifier in disposable workspaces. Set the display names to
   NorthApp and SouthApp and reverse their order. Use the shared
   [two-folder prompt](../scripts/continue_workspace_cases.py).
2. In each harness capture the first request. Read SouthApp's root,
   Copilot instructions, Claude router, policy and code in order.
   Use an approved root and verify exact bytes. Compare initial and
   final file manifests.
3. For the single-project test generate `sources("single02")`. Ask
   the greeting, apply just the three markers from the revised source
   set and compare the same conversation against a new one.
4. In Local Agent, read policy and code, change only the fixture policy
   externally, then explicitly reread both. Issue the known replacement
   through the editor tool only after both returns match. Check the
   read-back, Keep action, final disk bytes and process closure.
5. Run `python -m scripts.verify_copilot_delivery` and
   `python -m unittest discover -s tests -p test_copilot_delivery.py`.
   These commands validate published receipts and the synthetic
   implementation. They do not start VS Code.

The two project-order profiles and the single-project profile produced
39 accepted requests and 26 tool returns. The reporter checked every
call ID and path against private captures. Only relative fixture paths,
hashes, sizes and decisions are published. The next independent check
is the remote extension host. These local results do not verify a
reverse tunnel or explain a historical connection reset.
