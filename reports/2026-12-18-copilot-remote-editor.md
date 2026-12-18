# Remote SSH editing through a Windows loopback endpoint

[Follow-up with unsaved rules](2026-12-18-remote-editor-drafts.md) · Both hosts returned draft text through the file tool. Confirm the disk revision separately.

**Select Local in the session picker, Agent in the mode picker and
the custom endpoint in the model picker.** On both remote hosts, the
Copilot session showed the configured model in management but explained
that bring-your-own-key models were unavailable for that remote session.
After the switch to Local, all 44 accepted requests originated at the
remote endpoint. The service received them on Windows through SSH.

[Sanitized evidence](2026-12-18-copilot-remote-editor.json) ·
[Repeated skills and agents](2026-12-18-copilot-catalog-cost.md) ·
[Earlier transport comparison](2026-12-18-copilot-ssh-backend.md) ·
[Verifier](../scripts/verify_remote_copilot.py)

## What worked on December 18

The recording server supplied deterministic calls and replies. VS Code
opened a real Remote SSH window for each host and executed the file
tools against an isolated project there. No inference ran and no model
received editing credit. One earlier window timed out during startup,
before any chat. Its empty trace, unchanged fixture and cleanup were
verified. The two finished profiles are separate from that exclusion.

| Check | Host A | Host B |
|---|---|---|
| Remote VS Code server / Copilot Chat | 1.151.0 / 0.79.0 | 1.151.0 / 0.79.0 |
| Existing permission selection in the test | Default | Autopilot preview |
| Custom model in remote Copilot session | Unavailable | Unavailable |
| Custom model in remote Local session | Available | Available |
| Received through SSH / direct Windows | 22 / 0 | 22 / 0 |
| User turns with visible final replies | 12/12 | 12/12 |
| Complete initial instruction files in both chats | 3/3 | 3/3 |
| File reads / replacements | 9 / 1 | 9 / 1 |
| Saved implementation after closing the window | Exact | Exact |
| Controlled stream duration | 76.016 s | 76.015 s |
| Tool definitions on first greeting | 52 | 49 |
| Qwen4 estimated first input | 36,846 | 29,002 |

Host labels omit infrastructure identifiers. The Windows controller used
the installed Remote SSH 0.128.0 extension in fresh local profiles.
Host A already had the matching VS Code server. On B, Remote SSH
downloaded the matching editor server as part of connecting. We retained
that managed component. We made no permanent model, SSH, permission or
editor preference change. The test folders, test forwards and recording
listeners were removed after the runs.

## How we determined where requests originated

The same numeric port was available on Windows and inside the remote
host. Two independent Windows listeners distinguished the routes.
A request originating on Windows would reach the direct listener. A
request originating on the remote host would reach a loopback reverse
forward to the second listener. Both checked a random per-profile header,
the exact model alias and the Chat Completions route. Every accepted
request arrived through the second listener.

For this setup, Local describes the selected chat harness. A provider can
still resolve a loopback URL on the remote machine. Host A needed the
same selection as B despite having an existing extension host. Check
the selected harness after opening a new chat. Do not assume the editor
will preserve the selection. The [production route control](2026-12-18-copilot-ssh-backend.md)
tested the existing port independently. These fresh recording ports
let us distinguish the two origins.

## File and stream checks

1. The greeting retained the actual question and the complete synthetic
   root, Copilot and Claude instructions. The governing policy and
   implementation required explicit reads.
2. We asked for the initial policy and source. Both returned the
   original doubling rule with a 2,000 ms ceiling and the original
   Python implementation.
3. The remote fixture changed only the current policy. An explicit
   reread returned the 201-byte replacement with the 1,800 ms limit
   and the unchanged implementation. The tool omits terminal newlines.
4. Only after verifying both returns did the endpoint propose the
   predetermined replacement in the permitted file. VS Code displayed
   a three-line change. We checked the read-back and disk digests
   before and after Keep. The remote fixture controller verified the
   final file set again after closing the editor. The expected bytes
   match the [tested implementation](../tests/test_copilot_delivery.py).
5. Each stream sent an empty role chunk and 15 comment frames spaced
   about five seconds apart, with no answer text for about 75 seconds.
   Two content chunks followed, then a stop and a terminal marker.
   Both exact final messages appeared. Comment frames earned no credit.
6. A new chat on each host ran five marker turns and two more pairs
   of policy and implementation reads. All four reads per host matched
   the saved revisions. The prior transcript was absent from the new
   initial request. Opening a new chat discards useful history too.

## How to repeat

Use a dedicated profile and a disposable project on each authorized host.
Follow the [local fixture sequence](2026-12-18-copilot-project-edit.md)
with a 131,072 slot, a 98,304 input ceiling and a 16,384 reply allowance
on a controlled recorder. Keep the real server's limits truthful when
testing an actual model. Confirm the SSH workspace label, selected
model and where both the provider and tools run. Record each user
message, call ID, exact returned body, displayed final and final disk
hash. Keep raw prompts and credentials private.

Run `python -m scripts.verify_remote_copilot` and
`python -m unittest discover -s tests -p test_remote_copilot.py`.
The public checks rebuild the fixture hashes, source returns, timing
bounds, call order and catalog comparisons. The private collector also
matched the full requests, SSH origin, tool arguments, message history,
editor views and closure records. These commands do not relaunch VS Code.

The long stream proves this connection carried spaced keepalives.
It does not establish a silent timeout limit or the latency of model
generation. No claim is made that the existing production backend was
running or that earlier resets had one cause.
