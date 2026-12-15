# Bonsai direct-source prompt interrupted by Windows commit pressure

Bonsai PTQ1_0 became ready in **13.74 seconds** and received the
**378-token** source-only variant. Windows available commit fell to
**7.39 GiB**, below the **8 GiB** floor, before the worker received a
stream event. The exact implementation, syntax, output format and answer
quality remain unscored. The owned Job and process exited cleanly, and
the Windows event captures were identical.
[Verified request, timing and receipts](2026-12-15-bonsai-direct-source-commit-stop.json)

The original run received 352 tokens. The new run appended one
instruction asking the model to begin with the function definition and
omit fences, comments and docstrings. The preserved model weights,
runtime arguments, sampler, output limit and remaining prompt contents
match the plain compact-scheduler control.

The process peaked at **0.571 GiB private** and **2.750 GiB working set**.
Sampled free physical RAM stayed above **3.00 GiB**, with a minimum of
**3.01 GiB**. The final sample showed **3.63 GiB physical RAM free** even as
commit crossed the floor. Keep the existing floor on a fresh retry.
The separate 64-token series uses the original prompt to collect draft
counters under its own output cap.
[Original four coding runs](2026-12-15-bonsai-mtp-weighted-commit-stops.md)
