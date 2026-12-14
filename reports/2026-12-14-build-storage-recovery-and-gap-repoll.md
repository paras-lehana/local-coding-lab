# Build storage recovery and LFM3 admission retries

Compressed **687 compiler intermediate files** and independently
reopened every file to verify its original SHA-256 and file identity.
The files occupy **623.66 MiB** less disk space. All **45** linked
executables and libraries checked before and after kept their hashes.
The work touched completed, Ninja-logged `.obj`, `.lib` and `.exp`
files with one link inside the scoped build directories.
[Windows per-file NTFS compression](https://learn.microsoft.com/en-us/windows/win32/api/winioctl/ni-winioctl-fsctl_set_compression)

| Scope | Verified intermediates | Allocation reduction |
|---|---:|---:|
| Two Strata builds | 190 | 370.26 MiB |
| Three CPU and Tandem build pairs | 497 | 253.39 MiB |
| Total | 687 | 623.66 MiB |

E: reported **12.63 GiB** free before Strata compaction and
**12.87 GiB** at its immediate finish. It later reported **12.28 GiB**,
then **12.32 GiB** after the CPU and Tandem batches. A later recheck
reported **13.03 GiB** free, above the **12.5 GiB** benchmark
reserve. The reason for the intervening volume-level changes remains
unverified. File allocation and volume free-space readings therefore
remain separate. The Bolt-74B projector still requires about
**14.11 GiB** free for its transfer and the reserve.

## LFM3 shorter-RAM opportunity

The first observer closed after **91** samples, peaking at
**4.10 GiB**, with zero native requests. Qwen4's exact observer stayed
live. Its nearest sample was **0.011 s** before the early observer
closed and remained below admission. The first observer's terminal
receipt did not distinguish its individual exit conditions.

The replacement keeps checking the same Qwen4 process during transient
telemetry or insufficient time in the current arm. It can evaluate the
second prelaunch window after verifying that the first arm deferred
before creating a native Job. A Qwen4 review or native scope gives
Qwen4 priority. Execution still needs two eligible samples, **5.0 to
under 6.0 GiB** available RAM, and the existing disk, commit and
hardware guards.

Seven controls verified stale-sample recovery, temporary process
activity, accepted and rejected arm transitions, and priority for a
native scope. The live replacement remained active through **21**
samples with insufficient time in the first arm. It made zero model
requests during these checks.

[Byte receipts, runtime hashes and live observer evidence](2026-12-14-build-storage-recovery-and-gap-repoll.json) ·
[Original early-case design](2026-12-14-lfm3-q6-file-gap-registration.md)
