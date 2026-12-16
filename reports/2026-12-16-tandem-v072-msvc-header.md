# Tandem v0.7.2 Windows compiler check

The same MSVC syntax check failed with the unguarded Unix header from v0.7.0
and passed with the Windows branch from v0.7.1 and v0.7.2. The three release
files that carried the issue used the same header block within each tag.

| Release | Compiler outcome | Peak Job commit |
|---|---|---:|
| v0.7.0 | C1083 on `strings.h` | 101.3 MiB |
| v0.7.1 | Pass with the MSVC `_stricmp` mapping | 94.4 MiB |
| v0.7.2 | Pass with the MSVC `_stricmp` mapping | 94.2 MiB |

Each test wrapped only the exact upstream header block in the same tiny C++
program and invoked MSVC with `/Zs`. The three Windows Jobs and all owned
processes exited. The upstream `src/llama-moe-cache.cpp` and the fragments
used by the existing 20-case CPU policy fixture were byte-identical across
the three tags.

This verifies the Windows header fix and gives a source match to the earlier
CPU policy fixture. The full server build, GPU allocator changes and weighted
quality and speed checks are pending. The next full SM86 build should use the
pinned v0.7.2 source and the existing CMake admission. The earlier full
configuration deferred when available commit dipped below that gate.

[Native compiler evidence](2026-12-16-tandem-v072-msvc-header-native.json)
· [Existing policy fixture](2026-12-15-tandem-v070-windows-cache-policy.md)
· [Pinned Tandem changelog](https://github.com/ewhacc/tandem.cpp/blob/8a4d3518991f087e087a18d7a988af05f3be41bc/CHANGELOG.md#v072-2026-12-15)
