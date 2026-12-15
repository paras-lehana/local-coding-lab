# Qwen4 compact scheduler with the installed CPU launcher

The compact Qwen4 `ggml-base.dll` matched all **699 export names
and ordinals** from the installed CPU runtime and provided **394
distinct required imports** across seven dependent binaries. A fresh
isolated copy preserved every other binary and resolved the CPU-only
dependency closure. The replacement loaded and the stock server's
`--help` command exited successfully with the compact flag set.
[Installed ABI, manifest and Job receipts](2026-12-15-qwen4-compact-scheduler-installed-abi.json)

This establishes that the installed launcher accepts the isolated
replacement. The earlier dry allocator and arithmetic results still
apply to their own scopes. The first weighted stock-versus-compact
trial must verify the compact arena log and exact output before the
replacement is used for file-grounded or wide-context comparisons.
[Dry scheduler and cache evidence](2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)
