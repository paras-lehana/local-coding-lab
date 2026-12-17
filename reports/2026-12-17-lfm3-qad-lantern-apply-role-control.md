# Separating Continue Apply reasoning produces a valid saved patch

LFM3-1.7B QAD passed **5/5** isolated behavior groups on the file actually
saved by Continue. The Agent's initial request stayed byte-identical to
the earlier recovery run. The separate Apply request changed exactly one
field, `chat_template_kwargs.enable_thinking`, from `true` to `false`.
Both trials used the same model, native arguments and frozen worktree.

| Exact first Apply comparison | Shared Agent and Apply entry | Dedicated Apply entry |
|---|---:|---:|
| Thinking in the Apply request | On | Off |
| Apply request wall time | 25.38 s | 15.23 s |
| Reasoning in the Apply response | Present | 0 characters |
| First file saved by Continue | 75 bytes of reasoning prose | 442 bytes of valid Python |
| Actual saved-file behavior | Syntax error | **5/5** |

The model found the current replacement after the primary failed. Its first
edit implemented the quadratic delay with the 1,800 ms cap. The Agent later
requested another edit that would return the withdrawn 2,000 ms value. The
second Apply response still used thinking off. The operator rejected that
change, retained the exact first save, and closed the exercise when Continue
ended without a final reply. The refused draft passed **4/5** isolated
checks. The unchanged first and terminal saves passed **5/5** each. Keep
this as a successful Apply and save control with an incomplete Agent turn.

The tested Continue 2.0.0 configuration kept its `[chat, edit]` entry with
thinking enabled and the original 128-token reasoning budget. A second
entry pointed to the same local alias with `roles: [apply]` and set
`requestOptions.extraBodyProperties.chat_template_kwargs.enable_thinking`
to `false`. The registered 4K CPU slot, F16 K/V, reply cap and sampling
stayed fixed. The lab verified the outbound request before crediting the
configuration. [Continue Apply role documentation](https://docs.continue.dev/customize/model-roles/apply)

The Job and both owned processes exited. The closeout check noticed one
additional Windows event. Exact review identified EventLog record 91650,
level 4, event 6013. It reported 596,880 seconds of uptime, within one second
of the elapsed time since the current boot. All earlier records are still
present in the same order. Both event snapshots are preserved with their
distinct hashes. [Microsoft reboot-event reference](https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-unexpected-reboots-system-event-logs)

[Exact wire and saved-source evidence](2026-12-17-lfm3-qad-lantern-apply-role-control.json) ·
[Independent exact-save and refused-draft grades](2026-12-17-lfm3-qad-lantern-apply-role-control-grade.json) ·
[Canonical comparison](2026-12-17-lfm3-qad-lantern-apply-role-control-adoption.json)
