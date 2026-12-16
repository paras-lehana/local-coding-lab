# Tandem v0.7.2 Windows source is ready for configuration

The Windows build directory contains all **4,858 files** from Tandem v0.7.2
commit `8a4d3518991f087e087a18d7a988af05f3be41bc`. Every extracted file matched
its Git blob ID. The pinned archive is **39,815,280 bytes**. The unpacked
source totals **201,092,656 bytes**.

NTFS compression was applied to the lab-owned source directory. Drive E
free space increased by **113.82 MiB** during the operation. Every source
file matched its original Git blob afterward. The Windows SM86 configure
recipe matches the previously validated wrapper and starts with CUDA
devices masked. The full configure still requires **12.25 GiB of available
Windows commit** at entry. The build output directory has yet to be created.

The version's expert-cache source still matches the tested 0.7.0 policy
fixture. The earlier MSVC header check passed at v0.7.2. Configuration,
linking, and weighted benchmarking remain separate tasks.

[Verified source-stage receipt](2026-12-16-tandem-v072-windows-source-stage.json)
· [Earlier Windows compiler check](2026-12-16-tandem-v072-msvc-header.md)
· [Pinned upstream release notes](https://github.com/ewhacc/tandem.cpp/blob/8a4d3518991f087e087a18d7a988af05f3be41bc/CHANGELOG.md#v072-2026-12-15)

## First configure admission check

Windows reported **5.07 GiB** of available commit and **4.35 GiB** of
available physical RAM. E: had **12.73 GiB** free and passed the staged
disk threshold. The three model observers retained priority. The
configured 12.25 GiB commit floor still applies. The preflight launched
zero configure processes.
[Exact preflight snapshot](2026-12-16-tandem-v072-configure-preflight.json)
