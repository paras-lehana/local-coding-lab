# Strata on a 10 GB Windows GPU

17 December 2026. The signed Inkling CUDA probe hit its host RAM
floor during model startup. The [Section 1 experiment](inkling-gguf-section1-borrow.md)
removes a redundant host copy and preserves a same-binary copy control.

14 December 2026. The Qwen4 HotRod pack now has a verified Windows
layout that reuses offsets in two installed GGUF shards. The generated
dense file fell from **1.47 GiB** to **370.72 MiB** and all stored
payload bytes matched the original packer. See the exact revision and
reproduction steps in the [direct pack report](../../reports/2026-12-14-hotrod-qwen4-direct-pack.md).

Experiment started 18 October 2026. No production model selection has changed.
The requested article is a research lead, not a benchmark on this machine.

26October: the [article review](../../research/reviews/2026-10-26-qwen-articles.md)
reopens Flash-Next with GSQ-RCO Q2_0 and a separately staged0.1.50 engine.
The original IQ3_XXS/0.1.45 identities below remain historical evidence.
New hashes are additive entries in`artifacts.json`; no model score is inherited.

Pinned upstream: `Niko1221/Strata` v0.1.45, source
`477ac13cbe8e582c20484871ce459d20d82df09d`.
Windows CUDA archive: 165243142 bytes, SHA256
`a1d4cafb8319c253f3010ff118dbd5ed07c232056b939ac7735819559f3b859e`.

## Frozen starting plan

1. Verify whether 12 GB is enforced. Current upstream setup explicitly accepts
   the RTX 3080 10 GB with a speed warning; its agent guide mentions 8 GB.
2. Try our existing Qwen3.6 Q4 GGUF with MTP off. First use an 8K context,
   small GPU expert budget and a short native benchmark under resource guards.
3. If it fits, compare source-grounded coding and changed-file/history prompts
   using the lab's existing frozen fixtures. Record KV placement and actual
   inference controls; Strata's Qwen3.6 path does not use Flash-Next KV flags.
4. Evaluate Flash-Next memory/disk requirements with apps open before choosing
   its artifact. Favor correctness; a smaller pruned Coder is a different model.
5. Compare completed results to the existing llama.cpp baseline, separating
   runtime, quantization, model and context changes. Do not claim a 6x speedup
   from unlike models or incomplete answers. Retain the working Qwen baseline.
6. Consider a fork only if an identified limitation needs code changes. An 8 GB
   capacity simulation on a 10 GB card is not a real 8 GB hardware validation.

`guard.py` runs an explicit private JSON command in a Windows kill-on-close job,
checks free physical/commit/VRAM headroom and new WHEA events, and saves telemetry.
It requires Strata's installed Python environment and reviewed upstream
`serve/winjob.py`. A `stop.request` in the run folder stops only this owned tree.
It refuses a concurrent llama-server. It is experimental, not a generic launcher
or a replacement for production lifecycle controls.

The optional `stable_native_executable` guard setting names the exact absolute
native executable. After its first observation, an exit, replacement (including
PID reuse) or overlapping second engine ends the owned experiment. Startup is
limited by `native_start_timeout_seconds` (default300). The receipt is
`native-process.json`; frontend HTTP health alone is not proof of model readiness.
This prevents a request-triggered frontend retry from silently becoming part
of one benchmark. Configurations without the setting retain their old behavior.
The27October addition is prepared; offline and harmless-process checks must
pass after current inference stops before the new Strata trial uses it.

## Source fork and actual progress

[Experimental fork](https://github.com/paras-lehana/Strata/tree/experiment/qwen36-no-mtp),
with separate compatibility, pageable-arena and Windows source-view-trimming
commits. Its README explains the CUDA-only validation and remaining limits.
Read the [full task report](../../docs/tasks/2026-10-18-strata/2026-10-18-strata-on-10gb-v0.6.0.md)
before attempting a profile. A32K native smoke pass did not make the first API
profile safe: a later tool request crossed the VRAM floor. The64-token/no-graph
profile completes router-v1, history and TypeScript/SQLite collection. Results
include correct Python/history and observed TypeScript/SQLite defects.

The same-weight llama control also passes Python/history and scores TS5/6,
but its SQLite migration passes6/6. See [measured results](../../reports/2026-10-18-strata-qwen.json).
These are single-sample32K practical configurations. Keep the128K production
baseline; no editor or actual8GB result is implied.

The successful source build used CMake Release, CUDA enabled, sm86,
`STRATA_PORTABLE=ON`, `STRATA_Q6K_EXPERTS=ON`, `STRATA_MMQ_KQUANTS=ON`,
`STRATA_BUILD_TESTS=ON`, shared CUDA runtime and the manifest's pinned GGML.
Build target `strata-q36` with four jobs. CUDA13.3.33/MSVC14.50/CMake4.4.3
were isolated for this host; do not treat those paths as a global installer.
The fork document gives the native smoke command. For API serving use:

```text
--native <verified-Qwen-GGUF> --max-context 32768 --prefill 64
--mtp 0 --expert-vram 0.25 --cpu-threads 8 --no-graph
```

Set `STRATA_Q8_PACKED=0`, `STRATA_Q36_NO_MMQ=1` and
`STRATA_Q36_TRIM_GGUF=1` in the experiment child environment. The winning
serving profile does not use pageable experts. Strata's server JSON selects
the source-built executable, a tokenizer extracted from that GGUF, loopback
host, a separate port and the correct isolated CUDA DLL directory. The tested
template copy explicitly enables reasoning preservation; upstream frontend
kwargs do not forward that option. Preserve the original template/hash.

Run the explicit server command through `guard.py --config <private.json>
--output <new-private-run-directory>`. The configuration supplies `strata_root`,
absolute `command`, `lib_dirs`, child `env`, `max_seconds`, and the same guard
keys used in lab profiles. Tested load floors:22GiB RAM,24GiB available commit,
6000MiB VRAM; runtime floors:2.5GiB RAM,2GiB commit,600MiB VRAM,84C maximum.
The output directory's `stop.request` ends only that job. Stop production
through its ownership-aware controller before starting; restore it afterward.
Do not paste an experimental command into the production launcher.

## Pinned downloads

`artifacts.json` identifies exact revisions, byte counts and hashes. The download
helpers do not run an installer or start inference:

```powershell
python experiments/strata/download.py --data-dir E:/llm/Strata-data/models/flash-next
# Alternative: bounded parallel HTTP ranges, resumable completion journals.
python experiments/strata/range_download.py --data-dir E:/llm/Strata-data/models/flash-next --connections 8
# New Q2 capacity experiment; requires space for both shards plus headroom.
python experiments/strata/range_download.py --artifact-key flash_next_q2_candidate --data-dir E:/llm/Strata-data/models/flash-next --connections 4
```

Run only one downloader against a destination. Stop the first before switching.
The range helper can adopt a contiguous `.part` from the simple HTTP helper;
it cannot resume a sparse/random Xet incomplete file. Range files can have the
full final length before any range completes: use the journal's completed ranges,
not file length, to report progress. Only a complete byte-count/SHA256 match
publishes a `.gguf`. No model quantization or conversion occurs in a download.
Default concurrency is8; up to64 is accepted for a high-latency route. Each
connection reads at most1MiB at once. On this host64connections used about
140MiB RSS; this is a snapshot, not a portable memory ceiling.

Use `tools/iq_pack.py` from the pinned Strata checkout after both shards verify;
omit `--experts-bin` for direct GGUF views to avoid another roughly40GiB copy.
Its float conversion helpers and the optional MTP tools need llama.cpp's
`gguf-py` at the pinned commit in `setup.py`. If installing components manually,
set `STRATA_GGUF_PY` in the preparation process to that checkout's `gguf-py`
directory. This host reuses the already verified GGML/llama source checkout;
the Python import and Q2_0 enum check pass. No global Python package is replaced.
The historical Flash-Next configuration used a bounded expert-copy budget.
The new0.1.50 plan starts with plain mapped experts to avoid a full RAM copy.
Its `--kv-resident` and `--kv-grow` are different modes; native source excludes
bounded expert-copy mode from growth but does not explicitly exclude plain
mapping. Source eligibility is not proof of actual growth or acceptable paging:
observe enable/grow/trim events, expert slots and retained facts before claiming
success. These controls do not apply to the old Qwen3.6 path.

The native Flash pack requires `--spec 2` or greater even without MTP. To
measure no-draft inference, omit `--mtp`, use `--suffix-draft 0` and confirm
zero proposed drafts in the native timing log. This host's1200MiB reserve
crossed the600MiB free-device guard;3072MiB loaded. The quality profile sets
`STRATA_ROUTE_TAIL_SKIP=0` because the default7 omits some missed lower-ranked
expert contributions. Automatic prefill resolves to2304tokens here; record its
effective value. The32K/int8,10GiB expert-budget run passes the history case
but times out on both coding cases. It is not a recommended replacement.
See [Flash evidence](../../reports/2026-10-18-strata-flash.json) for every trial.

### Optional MTP follow-up

The tested MTP source is the official Qwen repository/revision in `artifacts.json`,
with31 tensors totaling5,214,301,696bytes. The private experiment fetched only
those checkpoint ranges, bypassed upstream `resolve_repo()`'s fallback to `main`,
and independently checked every size/SHA256 before packing. Do not treat a
successful download or upstream's cached verification stamp as that full check.
The manifest contains the expected hashes for an independent reproduction.

Using the pinned tools and verified tensor directory, preparation was:

```text
python tools/mtp_pack.py --src <verified-MTP-directory> --experts q2_0 --out <draft.gguf>
python tools/mtp_rt.py --gguf <draft.gguf> --out <draft-runtime-directory>
```

The main target weights stay unchanged. Add these native arguments to the
bounded Flash server profile, replacing its existing `--spec` value:

```text
--mtp <draft-runtime-directory> --mtp-draft-vocab <Strata>/data/draft_vocab_en.bin
--spec 4 --spec-min-p 0.5 --suffix-draft 0
```

The tested32K profile uses3072MiB reserve and either10 or14GiB resident experts,
with the same runtime stop floors. On this PC MTP consumes enough GPU memory
to reduce the expert cache904→361slots and auto prefill2304→256tokens. The10GiB
router still times out. Two deliberately capped probes improve at14GiB RAM,
but those probes do not provide coding quality evidence. Read the final task
report before selecting a configuration; neither generic MTP nor accepted draft
percentage guarantees a faster complete answer.

### RAM-backed KV result

The measured no-draft fallback adds `--max-context 131072 --kv-resident 32768`
to the10GiB expert/int8/3072MiB-reserve profile. Remove any prior max-context
argument rather than passing conflicting values. It allocates1.55GiB pinned
hostKV and selects1536-token prefill/799GPU expert slots. Actual logs show
KV reads fromRAM after processing more than32Kinput; the resident cache size
does not truncate the host history to32K.

The frozen51K history case rereads the changed file but ends with no final
answer. Two separately recorded final-turn replays recover6/6facts (unchanged
and medium effort). This is a delivery failure plus diagnostic recovery, not
a passed original workflow or128K accuracy validation. The MTP/head-alias
variant with12GiB experts/3584MiB reserve crosses the device-VRAM floor during
startup and is unscored. Keep those results separate; see the full report and
[replay evidence](../../reports/2026-10-18-strata-history-replays.json).

## Monitor checks

Use the isolated Strata Python environment for `guard.py` and `check_guard.py`:
they need `psutil` and the pinned checkout's `serve/winjob.py`. The latter checks
a forced preflight refusal, an owned-job resource stop and a nonzero deadline;
a separate harmless process must survive. Its evidence belongs outside Git.

`python -m unittest tests.test_strata_download -v` serves tiny synthetic HTTP
ranges, rejects wrong ranges and a wrong whole-file hash, and resumes
interrupted allocation/download state.
