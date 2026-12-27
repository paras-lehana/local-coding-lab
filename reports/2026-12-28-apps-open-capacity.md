# 28 December · Tune with the desktop open

Keep VS Code and Edge open. Diagnose a capacity rejection with the native allocation log and the owned Job receipt. Use physical RAM, available commit and free VRAM as separate measurements. Take one current snapshot before each launch, then advance to a qualified smaller experiment when a larger one cannot start.

## What we changed and measured

- Muse's previous 8K CPU run used about 0.50 GiB of Job commit. Mellum Instruct used 0.29 GiB and Thinking 0.29 GiB. The earlier 12 GiB commit entry was sized to cover a 4 GiB Job limit above the 8 GiB stop floor.
- The small Qwen CUDA control passed at four placed layers with a 1.5 GiB Job limit and Windows prefetch disabled. That limit did not transfer to Muse. The eight-layer Muse trial failed to allocate 2,539.32 MiB of device weights while the Job peaked at 1,605,562,368 bytes of its 1,610,612,736-byte cap. Device telemetry still showed about 6,318 MiB free. Repeating the same placement with the 4 GiB Job cap reached readiness. The patched runtime preserves the stock CUDA DLLs and changes only the known loader DLL. The mixed runtime was checked independently before testing Muse.
- Admit the tested GPU8 scope at 12.5 GiB commit, from the 8 GiB host floor plus the 4 GiB Job limit and 0.5 GiB startup margin. Check physical availability at 9 GiB and GPU free memory at 5,700 MiB at entry. Running floors stay 5 GiB physical, 8 GiB commit and 3,072 MiB GPU free. Use one process and stop at a new hardware event.
- When GPU8 is unavailable, check GPU4 at 11.5 GiB commit and 4,750 MiB free GPU memory. The 2.5 GiB Job cap is a new hypothesis to verify. A 5 GiB CPU working-set arm needs 11.5 GiB physical RAM, with a 1.5 GiB Job and 10.5 GiB commit entry. The lighter Instruct CPU profile can be designed around a 1 GiB Job limit, 0.75 GiB margin and 8 GiB floor. Verify that new profile on the same short request before using it for long coding.
- Budget admission only chooses scopes. It cannot verify backend readiness or guarantee a CUDA allocation. Record the requested cap, measured peak and exact failure before changing a cap.

For the measured desktop example:

```powershell
python scripts/tune_local.py --memory-plan reports/2026-12-28-apps-open-capacity.json
```

## Desktop memory audit

The first delegated snapshot had 9.64 GiB available RAM and 10.16 GiB available commit. Five later samples had 9.76–9.83 GiB RAM and 13.17–13.36 GiB commit. Standby pages already contributed to available RAM. Do not use a memory cleaner to count them again.

| Process or group | Private commit | Private resident RAM | Action |
|---|---:|---:|---|
| Patram Pylance | 2.07 GiB | 1.75 GiB | Important active workspace. Settings unchanged. |
| Local LLM workspace Pylance | About 1.22 GiB | About 0.81 GiB | Scoped scanning change only. See measured follow-up below. |
| Hackathons Pylance | About 0.50 GiB | About 0.24 GiB | A broad workspace can use a narrower scan if needed. |
| One Edge renderer | 2.05 GiB | 1.57 GiB | Match in Edge's task manager. Only an inactive tab is a candidate for sleeping. |
| WhatsApp and its WebView2 helpers | 1.95 GiB | 0.78 GiB | Largest confirmed optional app for physical RAM if unused. |
| Steam and helper processes | 1.22 GiB | 0.09 GiB | Mainly commit headroom. |
| Four Java language servers | 1.64 GiB | 0.11 GiB | Consider disabling Java only in workspaces without Java work. |

The figures are snapshots of private process counters, not guaranteed savings from a shutdown. The large Patram extension host is shared by multiple extensions. Docker Desktop is hosting local services. All apps and tabs remained open.

The Local LLM workspace rooted at the E-drive LLM folder now has `python.analysis.indexing=false` and `python.analysis.exclude` for model artifacts, caches, vendor trees, generated experiment data and usual ignored folders. Only that workspace file changed. A private exact backup was saved. The setting trades workspace-wide auto-import indexing for a smaller scan. Open-file analysis and installed extensions remain available. [VS Code Python settings](https://code.visualstudio.com/docs/python/settings-reference)

Turning indexing off alone still logged 22,186 source files. After the exclusions Pylance logged 639, **97.12% fewer**. The same PID used 59.48 MiB less private commit and 49.11 MiB less resident memory in a later reading than before either change. A second follow-up measured 4.48 MiB less commit and 8.98 MiB more private resident memory than baseline. The reduction in file enumeration is verified. No sustained memory reduction was demonstrated. No reload or global editor setting was applied.

## Results and next tests

### Muse placement and latency

One cold run per cell on the same prompt bytes, model file, 8K slot, F16 host KV, low effort, and 3 GiB resident working-set cap. Both runs generated 18 tokens, returned exact `READY` and closed cleanly.

| Placement | Visible reply | Completed reply | Prefill | Decode | Peak Job commit |
|---|---:|---:|---:|---:|---:|
| CPU | 392.42 s | 410.11 s | 2.43 t/s | 0.049 t/s | 0.50 GiB |
| 8 of 53 layers on RTX 3080 | 117.58 s | 122.56 s | 4.66 t/s | 0.193 t/s | 3.63 GiB |

The partial GPU profile completed about 3.35 times as fast on this greeting. Its lowest measured available RAM, commit and VRAM were 9.34 GiB, 9.21 GiB and 3,425 MiB. These are single-run timings with the desktop active and different backend libraries. The remaining latency makes this a useful quality candidate under a measured resource budget, with coding and saved-file results still pending. [GPU placement and memory receipts](2026-12-28-apps-open-tuning.json)

### Muse context and KV in RAM

| Context | Placement | Host KV precision | Full + sliding KV | What passed |
|---:|---|---|---:|---|
| 8K | 8 GPU layers | F16 | 104.00 + 87.75 = 191.75 MiB | Native greeting |
| 8K | 8 GPU layers | Q8_0 | 55.25 + 46.62 = 101.87 MiB | Startup, native rendering and token count |
| 32K | 8 GPU layers | Q8_0 | 221.00 + 46.62 = 267.62 MiB | Startup, native rendering and token count |
| 64K | 4 GPU layers | Q8_0 | 442.00 + 46.62 = 488.62 MiB | Startup, native rendering and token count |
| 128K | 4 GPU layers | Q8_0 | 884.00 + 46.62 = 930.62 MiB | Startup, native rendering and token count |

Q8 reclaimed 89.88 MiB of reserved KV at 8K. Across the Q8 arms, the full-attention cache grows with configured capacity, and the 39 local layers keep 2,304 cells. The new 64K and 128K profiles started at 12.72 and 12.48 GiB available commit with four layers on CUDA. The eight-layer launch gates for those two contexts were skipped on the snapshots of 11.83 and 12.42 GiB available commit. Moving four fewer layers freed enough commit to test coverage without changing the stop floors.

The native server counted 38,208 tokens with all remote tools and 22,832 with read and replace, including its special-token addition. With a 16,384-token reply allowance, the totals are 54,592 and 39,216. Both fit 64K and 128K. With an 8,192-token reply allowance, the reduced input totals 31,024 and fits 32K. Larger context reserves space. These probes never prefetched the full archived prompt into KV or generated with it. The next long test should vary actual input occupancy under one fixed slot size and verify the current source and exact saved edit.

### Mellum Thinking

The Thinking GGUF passed its full hash. Same 8K CPU configuration and same source request as Instruct after normalizing the model alias. Its greeting was exact, with first visible text at 8.704 s. The revised-rule turn reached the 1,024-token limit at 304.45 s. Its visible text included the expected revision and delay, but it also mentioned the distractors and never completed or cited the requested policy path. Its first visible text was at 186.27 s. The server logged a 512-token reasoning budget for that turn. [Thinking receipt](2026-12-28-mellum-thinking-first.json)

On the same request and total 1,024-token allowance, a 192-token reasoning cap moved first visible output from 186.27 s to 125.20 s, a 61.06 s gain. It mentioned the current policy path and correct rule values, but also mentioned the stale revision and hit the output limit again at 303.58 s. Total time for the 512-token arm was 304.45 s. The narrower run closed inside a 1 GiB Job limit and peaked at 0.294 GiB. This validates the compact CPU Job for the tested request. Smaller reasoning may expose text sooner and still leave the model repeating itself. A stricter final-answer contract is a better next test than another blanket increase in the reply limit.

### Queue decision

- Keep Qwen4 for linked-instruction coding. Reserve the faster eight-layer Muse profile for a matched short coding challenge when the measured commit margin allows it.
- Prefer the four-layer 64K Q8 profile when the job is mainly long instructions. The archived request fits with its original reply allowance. Use 128K for more input or more reply space after proving actual source recall.
- If neither profile can start, use the smaller qualified scope that the current snapshot admits and keep measuring useful work. Separate desktop configuration effects from model changes. Retain the lower memory gate only for the smaller demonstrated Job.
