# Windows memory available to the local model queue

The benchmark monitor's available commit agreed with Windows' independent
system-wide calculation to within **304 KiB** across six short samples. Available physical memory
agreed to within **8 KiB**. The calls were made in sequence, so some variation is expected.
[Counter data and exact artifact receipt](2026-12-15-windows-commit-and-standby-check.json)

| Reading | Observed |
|---|---:|
| System commit limit | 93.74 GiB |
| Available commit, six direct system samples | 5.40 to 5.51 GiB |
| Available physical RAM, WMI snapshot | 2.97 GiB |
| Standby already included in that snapshot | 2.94 GiB |
| Free and zero pages in that snapshot | 34.79 MiB |

Standby plus free and zero pages exactly matched the WMI available RAM
figure. Standby accounted for **98.86%** of that available RAM. Clearing standby
would leave the system's commit headroom unchanged. The local Ollama
endpoint reported **zero loaded models**, and the runtime inventory found
no active native inference or WSL process to unload. The check left the
user's applications and memory settings untouched.
[Microsoft definitions of physical availability and system commit](https://learn.microsoft.com/windows/win32/api/sysinfoapi/ns-sysinfoapi-memorystatusex)

The installed **Qwen3.5 0.8B Q6_K** file was fully checked against the
previously pinned SHA-256 using the existing 4 MiB unbuffered-reader
implementation. It read **639,029,248 bytes** directly and **256 tail
bytes** through a buffered handle in **0.59 s**. The exact hash matched.
This file check establishes artifact readiness for the queued 2K coding
comparison. It provides no measure of native weight residency or coding
quality. [Original artifact pin](2026-12-13-qwen35-0p8b-q6-acquired-and-queued.json)
