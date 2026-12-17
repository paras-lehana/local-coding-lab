# Tandem v0.7.2 Windows configure stopped at the RAM floor

The same pinned SM86 configure recipe started at 17:04 IST after eight
qualifying samples. CUDA devices stayed masked. At **5.67 seconds** the
host RAM guard stopped the owned compiler tree at **3.324 GiB available
RAM**, below its **3.35 GiB** floor. Available commit at the stopping
sample was **12.621 GiB** and there were no active engine or queue claims.
The Job peaked at **84.84 MiB** of private commit. Its cleanup receipt
confirmed the owned processes exited and the Job was empty.

The lab preserved the partial CMake directory, scratch and logs on E:.
The source checkout and pinned launch recipe still match their published
hashes. There was no complete CMake cache, Ninja graph or server binary
in the interrupted output. This configure dispatched zero model requests.

The fresh retry kept the current monitor floors. To compare against the
first start, it waited for eight samples with at least 256 MiB more
available RAM than the prior last admission sample. Its 65 samples peaked
at **3.762 GiB** against that **3.803 GiB** comparison condition. It
launched zero processes. The next useful result is a complete generated
graph and then a separately admitted single-thread build. Measured model
performance still requires the same-weight upstream comparisons.

[Sealed configure and retry evidence](2026-12-17-tandem-v072-configure-ram-stop.json) ·
[Exact source pins](2026-12-16-tandem-v072-windows-source-stage.md)

A later owned configure completed and its generated graph validated 344
actions. The incremental build now has 33 preserved output entries.
[Later configure and build checkpoint](2026-12-17-tandem-v072-configured-build-checkpoint.md)
