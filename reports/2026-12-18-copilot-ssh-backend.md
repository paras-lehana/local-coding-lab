# Remote SSH can be connected while the model is offline

**Both existing SSH routes carried a complete Chat Completions stream
when the Windows destination was listening.** With no backend, Node
reported `UND_ERR_SOCKET` on both hosts. An SSH listener alone is a
poor model readiness check.

[Redacted observations](2026-12-18-copilot-ssh-backend.json) ·
[Local editor experiment](2026-12-18-copilot-local-delivery.md) ·
[Verifier](../scripts/verify_copilot_delivery.py)

## What we checked

On December 18 the Windows profile had two loopback custom endpoints.
The direct entry used port 8080. The SSH entry used port 18888.
The existing reverse forwards connected each remote loopback port
18888 to Windows loopback port 8080. Windows also had a local forward
via host A, allowing the SSH entry to be tested from the PC.

The public record uses anonymous labels. Host A had a matching active
extension host. Host B had the VS Code server installed and a live
forward. No matching extension host was observed there. We used the
Node executable from each VS Code server installation, version 24.22.3.
These were direct HTTP requests from those runtimes. There was no
remote editor chat submission in this experiment.

| Connection | No Windows backend | Separate temporary route | Existing route with test backend |
|---|---|---|---|
| Remote A | Socket error | HTTP 200, exact stream | HTTP 200, exact stream |
| Remote B | Socket error | HTTP 200, exact stream | HTTP 200, exact stream |
| Windows return path via A | Remote disconnected | Outside this test | HTTP 200, exact stream |
| Windows direct | Connection refused | Separate test listener | Served the original routes |

The two temporary forwards went to fresh loopback ports and were
released after each control. For the existing-route test we verified
the Windows port was idle, bound it exclusively for 2.859 seconds and
accepted only short-lived per-request test tokens and a fixed synthetic
body. The responder rejected any unrelated request. It did not record
unrelated bodies or credentials. All three paths returned identical
bytes, with two delta frames and a terminal marker. Both Node clients
observed three chunks. Network stacks can coalesce those chunks, so
the exact bytes and final marker are the important checks.

The original SSH processes remained in place. After closing the
responder we confirmed Windows port 8080 was idle again and its
forwarded health request disconnected again. No service, remote
configuration or startup setting was changed. The successful transfers
used synthetic frames and no model. No external API was involved.

## What to check when chat fails

1. Check the local server process and its own health response first.
   A sleeping server that keeps a listener can potentially wake. A
   stopped server needs a launcher or another process to accept traffic.
2. Verify the configured alias and actual slot on the backend. Confirm
   the client delivers the question and current project rules. The
   [budget sweep](2026-12-18-copilot-local-delivery.md) found failures
   both before and after a request crossed the client boundary.
3. Confirm the correct extension host can reach the loopback URL.
   Check the complete stream from that host, then the actual chat UI.
   A local return path can succeed independently of a remote UI.
4. During a slow request collect backend lifecycle, prefill progress,
   first output and stream closure together. A short successful control
   cannot rule out a later timeout, restart or network drop.

The original error text is consistent with a missing destination.
These observations do not identify the cause of historical resets
while inference was running. The live remote client and long-stream
cases remain open. Run `python -m scripts.verify_copilot_delivery` to
check public request and response digests, route coverage and cleanup.
