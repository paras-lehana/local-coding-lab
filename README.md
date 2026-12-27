# Local Coding Lab

[28 December plan](docs/tasks/2026-12-28-local-models/2026-12-28-muse-and-strata-v0.13.16.md) · [Qwen4 results](reports/2026-12-28-qwen4-paired.md) · [Muse Glimmer](reports/2026-12-28-muse-glimmer.md) · [Strata guide](docs/strata-config.md) · [Article summaries](articles.md)

**New in 0.13.16** — plan a model-specific comparison with `python scripts/tune_local.py --plan muse`. Use `--compare reports/2026-12-28-qwen4-paired.json` instead to inspect the seven recorded request pairs. Both commands work offline. The plan describes experiments and the comparison reports observed timings and review outcomes. Neither starts a server or modifies editor settings.

For an apps-open machine, `python scripts/tune_local.py --memory-plan reports/2026-12-28-apps-open-capacity.json` shows which ordered scope fits the saved snapshot. Replace the snapshot with fresh measurements before selecting a profile. The [apps-open experiment](reports/2026-12-28-apps-open-capacity.md) includes measured CPU and GPU limits, four host KV sizes and the least disruptive editor changes.

[Latest comparison table](reports/2026-12-18-experiment-tables-builds-v1/index.md) ·
[Five tasks on six settings](reports/2026-12-18-five-coding-tasks.md) ·
[Which answers can order a build?](reports/2026-12-18-builds-and-schedules.md)

Seven of 23 saved dependency answers passed all 384 graph variants
twice. Two compact models tied at 336 despite failing on different
inputs. The five-task comparison separates code that runs from code
ready to paste into a source file.

[Interval correctness](reports/2026-12-18-interval-output-and-mutation.md) ·
[Drafts and chat saves](reports/2026-12-18-editor-drafts.md) ·
[Interval comparison table](reports/2026-12-18-experiment-tables-interval-review-v1/index.md)

An answer can find the right times and still fail because it changed
the caller's list. The latest comparison separates missing time,
adjacent pieces and changes to input data.

[Stock and invoice table](reports/2026-12-18-experiment-tables-archived-invoices-v1/index.md) ·
[Stock and invoice tests](reports/2026-12-18-archived-invoices-and-stock.md) ·
[Five CSV bugs to test](reports/2026-12-18-csv-factorial.md) ·
[When a deleted file still reaches Copilot](reports/2026-12-18-editor-deleted-policy.md) ·
[CSV code from 16 responses](reports/2026-12-18-csv-retention.md)

On the Windows fixture a new chat could still return a deleted
policy. Require an up-to-date index before editing. The new coding
comparison also shows why to test memory use alongside correct output.

[Compare Continue and Copilot on one saved edit](reports/2026-12-18-matched-editors.md) ·
[Check a missing question](scripts/check_editor_question.py) ·
[Qwen4 effort in Strata](reports/2026-12-18-strata-083-effort.md)

[Select tools for a remote project](reports/2026-12-18-copilot-tool-picker.md) ·
[Flash-Next prompt sizes in Strata and llama.cpp](reports/2026-12-18-flash-strata-editor.md)

[Check whether a real editor request fits](experiments/editor-budget/README.md) ·
[See the 58-model comparison](reports/2026-12-18-editor-slot-budget.md)

The largest remote Qwen4 request needed 90,047 tokens including its
reply allowance. A smaller tool list and removing exact repetitions
brought the offline projection to 51,139. Check the backend slot
before increasing the editor's advertised context.

[Remote SSH setup and saved edits](reports/2026-12-18-copilot-remote-editor.md) ·
[Check repeated skill lists](reports/2026-12-18-copilot-catalog-cost.md)

For these remote workspaces, select **Local** in the session picker,
**Agent** in the mode picker and the custom model. The provider
connected from the remote host. On one system two repeated updates
accounted for 23,236 estimated tokens in a single request.

[Why a greeting can fail in Copilot](reports/2026-12-18-copilot-local-delivery.md) ·
[Changed instructions and a saved patch](reports/2026-12-18-copilot-project-edit.md) ·
[Testing both SSH paths](reports/2026-12-18-copilot-ssh-backend.md)

The editor displayed 23 replies to 35 controlled greetings. Only 16
requests contained both the question and all three instruction
files. The first tested slot that preserved both in every mode was
64K. Check request content and backend availability before tuning.

[Choosing the right project](reports/2026-12-18-continue-multi-root.md) ·
[Finding the current rule in a long file](reports/2026-12-18-continue-locate-policy.md)

In the tested two-folder Continue workspace, 14 of 20 relative reads
silently returned the other project's file. All 20 verified absolute
reads reached the target. Use a dedicated project window when rules
conflict. For a long policy, verify the section and its revision
before deciding which code to edit.

[How to refresh Continue rules and keep the conversation](reports/2026-12-18-continue-saved-rules.md) ·
[Seven correct programs compared](reports/2026-12-18-merge-copy-work.md) ·
[Current tables](reports/2026-12-18-experiment-tables-merge-copy-work-v1/index.md)

A saved instruction change in VS Code brought both new rules into
the next request. Opening the file alone left the old rules in
place. On the coding side, both Inkling answers avoided repeatedly
copying nested data in the same four-source task.

[RTX 3080 model rankings and eleven article takeaways](reports/2026-12-18-rtx3080-decision.md) ·
[When to refresh Continue instructions](reports/2026-12-18-continue-instruction-refresh.md)

On this Windows installation, both reload tests picked up edited
workspace rules. Starting a new chat alone still sent the old rules.
Use a verified file read to keep a conversation going after an edit.

**Coding with instruction files in Windows Continue?** In the
[linked rule tests](reports/2026-12-18-continue-linked-rules.md), the initial request included
`AGENTS.md` and skipped the bodies of linked files. An explicit
read recovered the edited revision while the system message still
held the old one. [Two greeting checks](reports/2026-12-18-continue-title-and-fresh-read.md)
also isolated the extra call for a title. Use the local
[Qwen4 prompt counter](scripts/measure_qwen4_request.py) and
[repeated-read checker](scripts/check_continue_progress.py) on
saved requests. Both keep the text on your computer.

**If your coding assistant misses a rule, check the search result first.**
[22 Windows editor checks](reports/2026-12-18-continue-search-and-read.md)
found that stock Continue search returned a match in 3 of 10 positive
projects. Asking for the exact two lines worked 22 times, including
inside `.github` and `.claude`. Separately, a [review of 22 real model
sessions](reports/2026-12-18-lantern-read-repetition.md) found a small Qwen
asking for the same missing file 33 times with an 8K window.

**Check a citation before trusting it.** In [12 Continue sessions](reports/2026-12-18-continue-line-ranges.md)
a request for line 4 of a three-line file returned line 3 again.
Multi-line reads recovered late rules that whole-file reads lost.
Use the [local span checker](scripts/check_continue_span.py) with
the source version you intend to use.

**Which file will the assistant see?** In [six Continue trials](reports/2026-12-18-continue-unsaved-sources.md)
the opening request contained none of our markers. The read tool
delivered unsaved edits in both nonempty cases, including a
100,042-byte document. Check the version on screen before relying
on a file citation.

**What did 34/34 miss?** We replayed [20 successful cache answers](reports/2026-12-18-ttl-translated-clock.md)
from ten models at four clock scales. Qwen4 lost live entries at two
integer boundaries. It also had the most defensive input validation.
Read the [model comparison](docs/models.md) by task before picking a model.

**A 131K context can still miss the last instruction.** In
[15 VS Code checks](reports/2026-12-18-continue-read-boundaries.md), Continue 2.0.0
delivered only the first 100,000 bytes of some closed files. Opening
the saved document and explicitly reading again restored both tested
tails. [Check file sizes locally](scripts/check_continue_read_risk.py)
with `python -m scripts.check_continue_read_risk AGENTS.md articles.md`.

**18 December · Continue displayed the obsolete file value.**
In [four real editor sessions](reports/2026-12-18-continue-provisional-file-answer.md) using recorded
Q8 responses, forwarding text beside a read left the old value
visible and sent it back in both follow-ups. Withholding that text
removed it in both sessions. A failed read also conflated an
absent file with an inaccessible one. No model score was added.

**18 December. A restart interrupted one CPU-only Inkling test.**
Windows reported a fatal memory error during prompt processing.
Four connection keepalives arrived with no model output. This trial
has no accuracy score. [Evidence and remaining uncertainty](reports/2026-12-18-inkling32-whea124-stop.md)

**What happens if a file changes after the assistant answers?**
On a small Qwen model, optional reads produced 4/24 correct answers.
Requiring a read gave 24/24, but 20 replies carried the old answer
alongside the tool call. The final answer was correct after the read.
[See the matched cases, timings and implications for editors](reports/2026-12-17-qwen35-0p8b-prior-answer-format.md)

**17 December. Why a local agent spent 19 minutes on four file calls.**
Inkling's 3K Continue run reprocessed the prompt every turn.
Two context checkpoints reduced the same four calls from 1,179 to
440 seconds. At 4K the question survived the sixth request, but
the model restarted its reasoning 26 times and missed the cutoff.
See [per-turn cache reuse, timings and remaining failures](reports/2026-12-17-inkling32-lantern-live-cache.md).

**17 December. Can a coding assistant follow both instruction files?**
Across 19 live Continue runs, five followed the complete route through
the project rules. A 4K session left correct code after a human blocked
a regression. An 8K session cited the right rule but saved a faulty cap.
[Read the comparison and reproduce the table](reports/2026-12-17-lantern-live-comparison.md)

**17 December. When an instruction changes, does the assistant reread it?**
On Qwen3.5 0.8B, two file tools and automatic choice gave 10/24 correct
answers. Requiring a call raised that to 21/24. The earlier single
required read and structured answer scored 12/12. Some tool requests
included an old answer before the file was read. Check the actual
return before accepting an edit.
[Compare all tool policies](reports/2026-12-17-qwen35-0p8b-competing-tools.md) ·
[Reproduce the table](scripts/compare_protected_path_tools.py)

**17 December. Current results and next tests.** The Windows RTX 3080
campaign has measured 58 trained checkpoints. Qwen4-35B-A3B Q4 leads
the project-instruction and saved-edit tests so far. Recursive Flint
leads the broad frozen coding set. All three Bonsai 2.5 27B packings
passed the four-source implementation under their completed profiles.
In a separate small-model trial, requiring a fresh read and a structured
answer fixed stale file results. In Continue, the same Qwen4 request
took 362 seconds to ask for a file at 3 GiB resident and 619 seconds at
1.25 GiB. Both requested the correct file. Only the 3 GiB run saved a
verified change. A fresh edit after the policy changes is still open.
[What took ten minutes in Continue](reports/2026-12-17-qwen4-continue-residency.md) ·
[File freshness test](reports/2026-12-17-qwen35-0p8b-tool-freshness.md) ·
[Rankings by workflow](docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#ranking-for-this-workstation) ·
[December article reviews](research/reviews/2026-12-17-december-article-recheck.md) ·
[Model-by-model evidence index](docs/model-coverage.md) ·
[Experiment coverage and pending cases](docs/experiment-matrix.md)

**16 December. Test stricter output on two compact models.** A lowercase
severity enum brought Qwen3.5 Q8's screenshot result from 10/12 to 12/12.
LFM3 QAD's JSON source envelope completed quickly but copied the buggy
input code with its filename, even after a corrective cue. The ledger has
**2,675 attempts across 2,129 configurations**.
[Visual diagnostics](reports/2026-12-16-qwen35-q8-4k-typed-severity.md)
? [Structured code comparison](reports/2026-12-16-lfm3-qad-four-source-schema.md)

**16 December. Compare implementation from four project files.**
Qwen3.5 Q4, Q6 and Q8 repeated the buggy function and passed 0/6 isolated
behavior groups. Three LFM3 Q4 conditions stopped before a complete answer.
The ledger has 2,656 attempts across 2,110 configurations.
[Matched implementation results](reports/2026-12-16-qwen35-attachment-implementation.md)

**16 December. Complete all three compact Qwen weight controls.**
On the same four attachments Q4 scored 0/6, Q6 scored 2/6 and Q8
scored 1/6. The ledger has 2,650 attempts across 2,104 configurations.
[Matched precision results](reports/2026-12-16-qwen35-four-attachment-precision.md)

**16 December. Match LFM3 precision at two resident limits.**
Q6 gave the best compact four-file review at 5/6 in 456.64 s.
Stock Q4 got 3/6 in 54.57 s. The larger Q6 resident profile
decoded faster and stopped on host RAM. The ledger has
2,648 attempts across 2,102 configurations.
[Exact precision and RAM comparison](reports/2026-12-16-lfm3-continue-precision-and-residency.md)

**16 December. Compare two compact models on four attached files.**
Qwen3.5 Q6 scored 2/6 in 16.44 s. LFM3 QAD at a 128-token reasoning
budget scored 4/6 in 55.74 s. At 256 reasoning tokens LFM3 scored 3/6. There are 2,645
attempts across 2,099 configurations.
[Matched native read-only results](reports/2026-12-16-qwen35-q6-continue-read-only.md)

**16 December. Bound LFM3 QAD reasoning on four attached files.**
The default spent all 1,024 tokens before showing text. A 128-token
reasoning budget completed the same question in 55.74 s and scored
4/6. The ledger has 2,643 attempts and 2,097 configurations.
[Paired attachment replay](reports/2026-12-16-lfm3-qad-continue-read-only-reasoning.md)

**16 December. Pass the frozen screenshot with a severity enum.**
The Qwen3.5 Q6 reply moved from 10/12 to 12/12 fields and still
passed omission. The ledger has 2,641 attempts and 2,095 configurations.
[Matched schema constraint](reports/2026-12-16-qwen35-q6-4k-typed-severity.md)

**16 December. Repeat the screenshot omission cue on Qwen3.5 Q8.**
Q8 and Q6 gave identical final text for the screenshot and omission.
Both passed omission and scored 10/12 fields on the screenshot.
The ledger has 2,639 attempts and 2,093 configurations.
[Matched Q6 and Q8 results](reports/2026-12-16-qwen35-q8-4k-typed-abstention.md)

**16 December. Verify missing-image abstention on Qwen3.5 Q6.** A
schema gave valid JSON but left three invented diagnostics on the
omission control. Adding one explicit cue fixed omission and the
redacted commit. The screenshot still scored 10/12 fields. The ledger
has 2,637 attempts and 2,091 configurations.
[Matched schema and cue](reports/2026-12-16-qwen35-q6-4k-typed-vision-controls.md)

**16 December. Score Qwen3.5 screenshot reads across Q6 and Q8.** Both
decoded 882 image tokens and copied 10/12 fields in fenced arrays.
Both omitted-image responses invented diagnostics. The ledger has
2,633 attempts and 2,087 configurations.
[Matched vision evidence](reports/2026-12-16-qwen35-q6-q8-4k-screenshot.md)

**16 December. Verify Bolt E4B image delivery on CPU.** It decoded
253 image tokens before the available-RAM stop. Its no-image answer
invented two rows. The ledger has 2,629 attempts and 2,083 configurations.
[Native image and omission cases](reports/2026-12-16-bolt-e4b-4k-screenshot.md)

**16 December. Recheck exact citation wording at 18,445 input tokens.**
The cold and repeated replies reached the output cap. The edited
reply recovered 7/7 facts and 2/6 exact paths. The ledger has 2,627
attempts, 2,081 configurations and 58 native-reply checkpoints.
[Matched citation-path comparison](reports/2026-12-16-qwen35-q8k-q4v-citation-paths.md)

**16 December. Compare typed and untyped LFM3 Q6 finals.** The typed
reply finished in 67.74 seconds and scored 3/9 facts and 1/8 exact
citations. The untyped reply reached its token limit. The ledger has
2,623 attempts, 2,077 configurations and 58 native-reply checkpoints.
[Matched final-only test](reports/2026-12-16-lfm3-q6-literal-typed-no-tools-pair.md)

**16 December. Compare escaped and literal Unicode in LFM3 Q6.** The
literal arm saved 40 prompt tokens. Both replies exhausted 2,048 tokens
without completing the JSON. The ledger has 2,621 attempts, 2,075
configurations and 58 native-reply checkpoints.
[Matched Unicode comparison](reports/2026-12-16-lfm3-q6-literal-unicode-bounded128.md)

**16 December. End LFM3's hidden reasoning and check the visible result.**
The 128-token cap brought text at 37.29 seconds. It filled the
2,048-token allowance with analysis and returned no complete JSON.
The ledger has 2,620 attempts, 2,074 configurations and 58 native-reply
checkpoints. The literal-Unicode continuation is the next matched test.
[Measured result](reports/2026-12-16-lfm3-q6-bounded128-final2048.md)

**16 December. Complete the three-quant event coding comparison.** Q4 and Q8
hit the output cap. Q6 finished and passed 1/12 isolated behavior groups.
The ledger has 2,619 attempts, 2,073 configurations and 58 native-reply checkpoints.
[Measured code comparison](reports/2026-12-16-qwen35-event-1536-three-quants.md)

**16 December. Close LFM3's longer file replay.** The original 2,117 input
tokens used the full 2,048-token output allowance without producing visible
text. The ledger records 2,616 attempts and 2,070 configurations.
[Verified token-limit result](reports/2026-12-16-lfm3-q6-final-output2048.md)

**16 December. Complete all four cache settings at 18,421 occupied tokens.**
Q4/Q4 preserved the Q8/Q8 scores and saved 96 MiB of CPU KV. Q4/Q8 repeated
a citation key twice, then returned seven facts and three exact paths on
the edited turn. The ledger has 2,615 attempts and 2,069 configurations.
[Four-setting comparison](reports/2026-12-16-qwen35-q4-18421-slot32k-reverse-kv-extended-600.md)

**16 December. Compare strict citations after a source edit.** The 18,421-token
Q8/Q4 CPU cache test used 156 MiB and recovered all six exact paths after the
edit. Cold and repeat selected the right files with an extra `File:` label.
The ledger has 2,611 attempts, 2,065 configurations and 58 observed checkpoints.
[Native result and citation audit](reports/2026-12-16-qwen35-q4-18421-slot32k-mixed-kv-extended-600.md)

**16 December. Updated article decisions and measured model ranks.** Qwen4
Q4 leads the real file-and-edit tests. The extended 18,421-token Q4/Q4 cache
trial completed and matched the Q8/Q8 fact and citation scores. The ledger
records 2,607 attempts, 2,061 configurations and 58 checkpoints with native replies.
[What the articles change and current ranks](docs/tasks/2026-12-11-december-article-review/2026-12-16-decision-and-ranking.md)

**16 December. Measure the longer LFM3 Q6 reply and start long Qwen context.**
LFM3 spent all 1,536 output tokens in 189.65 seconds after receiving
six archived tool results, with zero visible text. The original six
weighted profiles carried into a fresh admission window. The measured
handoff started the previously deferred Qwen 18,421-token Q4/Q4 replay.
The ledger has 2,601 attempts across 2,055 configurations.
[LFM3 result and measured handoff](reports/2026-12-16-lfm3-q6-final-output1536.md)

**16 December. Complete the four-way CPU KV comparison.**
Q4 keys with Q8 values reserved 156 MiB and returned 7/7 facts and
2/6 exact citations on cold and repeat. Every cache setting missed
all six citations on the edited turn. The complete replies passed
review after a Windows uptime record paused the queue. The ledger
has 2,600 attempts across 2,054 configurations.
[Four settings and exact evidence](reports/2026-12-16-qwen35-q4-4129-slot32k-q4k-q8v.md)

**16 December. Test LFM3's failed-file cue with a matching success control.**
The cue recovered four of seven required null values after a failed read
and cut the successful-read result from nine correct facts to three. The
campaign has 2,596 sealed attempts across 2,050 configurations.
[Matched results and grammar](reports/2026-12-16-lfm3-qad-override-error-cue.md)

**16 December. Compare three KV formats on the same 32K CPU history.**
Q4 keys and values reserved 108 MiB of cache versus 204 MiB at Q8/Q8.
Qwen3.5 recovered all seven facts with two exact citations on cold and
repeat. The campaign now has 2,594 sealed attempts across 2,048
configurations.
[Matched native results](reports/2026-12-16-qwen35-q4-4129-slot32k-q4-kv.md)
[Latest queue and open tests](docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)

**15 December. Verify the next compact coding comparison.**
The three installed Qwen3.5 0.8B quants share identical tokenizer
records. Their pending 2K coding test and the weighted Qwen4 and LFM3
tests now share one serial observer. The Windows memory cross-check
found no loaded model to unload and confirmed the commit readings.
[Windows resource check](reports/2026-12-15-windows-commit-and-standby-check.md) | [Profiles and verified input](reports/2026-12-15-weighted-and-qwen35-2k-admission-closeouts.md)

**15 December. Finish the unrestricted Qwen3 extension attempt.**
The matrix has **2,465 sealed attempts across 1,926 configurations**.
Qwen3 Q8 generated past the original output limit, then stopped on the
physical RAM guard with no visible code. Eleven checklist entries
across four models now point to the latest verified evidence.
[Native result](reports/2026-12-15-qwen3-q8-unrestricted-1536-ram-stop.md) | [Checklist evidence](reports/2026-12-15-four-model-current-checklist-evidence.json) | [Matrix](docs/experiment-matrix.md)

**15 December. Source-only wording and next-model admission.** The
matrix now has **2,463 sealed attempts across 1,925 configurations**.
The extra source-only wording did not produce complete Qwen3 Q4 code.
The next Qwen4 and LFM3 admission window peaked at 9.165 GiB commit,
below 12 GiB required.
[Qwen3 replay](reports/2026-12-15-qwen3-q4-event-direct-source.md) | [Next-model scope](reports/2026-12-15-qwen4-or-lfm3-grounding-admission.json) | [Matrix](docs/experiment-matrix.md)

**15 December. Matched Qwen3 weight precision and hosting checks.** The
matrix has **2,461 sealed attempts across 1,924 configurations**. Qwen3
0.6B Q8 completed the event-reconciliation task and reproduced its prior
1/12 implementation. The Q4 reply stopped inside the code at the output
cap. The short Bonsai drafting arms and weighted Qwen4 scheduler check
closed without sending requests.
[Matched quant results](reports/2026-12-15-qwen3-event-q4-q8-matched-b13016.md) | [Matrix](docs/experiment-matrix.md)

**15 December. Bonsai capacity and the next Qwen4 check.** The current
matrix has **2,455 sealed attempts across 1,918 configurations**. Thirteen
Bonsai CPU resource and timeout cases retain their exact settings with
coding scores unassigned. Qwen4's isolated compact scheduler now passes
the installed CPU launcher checks.
[Matrix](docs/experiment-matrix.md) · [Bonsai 64-token controls](reports/2026-12-15-bonsai-draft-counter-cap64-capacity-stops.md) · [Qwen4 ABI](reports/2026-12-15-qwen4-compact-scheduler-installed-abi.md)

**15 December · Bonsai direct-source control.** The revised 378-token
coding prompt was dispatched. Windows commit pressure stopped the owned
CPU server before any response fragment. The original prompt remains
the baseline for the 64-token draft-counter series.
[Exact request and stop evidence](reports/2026-12-15-bonsai-direct-source-commit-stop.md)

**14 December, 22:19 IST.** Bolt 74B's vision admission window closed before
load after 590 checks. The LFM3 Q4 inventory and worker-pool observer verified
Bolt's receipt and began its own RAM checks. The first sample had 3.76 GiB
available against 5.25 GiB required. HotRod's lookup comparison remains next.
[Verified handoff](reports/2026-12-14-bolt74-vision-to-lfm3-release.json)

**15 December 2026.** Native replies cover **all 58** trained checkpoints, with **2,405 sealed attempts across 1,905 configurations**. Expanded checklists remain open. Qwen4 Q4 leads linked instructions and the verified editor edit, passed all four supplemental dependency cases, and reproduced 8/8 on the frozen JavaScript merge. Original Flint leads the broad frozen coding suite, and GPT-OSS medium passed 20/20 strict SQLite checks. Qwen3 0.6B Q8's JSON mode made five previously fenced Hindi and Hinglish replies valid objects, with two exact answers. Its event-reconciliation reply scored 1/12. The matched thinking-on comparison waits for RAM, and Bolt 74B vision and Qwen3 Q4 remain open after their admission windows expired. [Serial run order](docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md) · [Event result](reports/2026-12-15-qwen3-q8-event-result.md) · [Indic controls](reports/2026-12-14-qwen3-q8-indic-format-and-length.md) · [Current rankings](docs/tasks/2026-12-11-december-article-review/2026-12-13-article-decisions-and-current-ranks.md) · [Article reviews](articles.md#9-december-2026--eleven-articles-on-local-coding) · [Configuration tables](docs/experiment-matrix.md)

**11 December 2026.** The lab has **55 checkpoints with observed responses out of 58**. Qwen2.5-Coder-32B IQ2_XXS returned both short literals. DeepSeek R1 Distill Qwen 32B returned terminal literal replies, and all four archived-history runs reached their deadline. K2 Horizon MoVA IQ2_XXS received all six source bodies at low effort and exited with an empty visible answer. Qwen4 35B Q4 leads our six-file instruction test with **9/9 facts and 8/8 grounded citations**. Continue saved its generated Python edit in **19m 03s**, and the exact file passed **6/6 isolated test groups**. The live changed-rule result remains open. [Rankings and queue](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md) · [K2 file result](reports/2026-12-11-k2-iq2-cpu4k-files-low-closed.json) · [Saved code grade](reports/2026-12-11-qwen4-continue-exact-saved-merge-behavior.json) · [Configuration tables](docs/experiment-matrix.md) · [Article reviews](articles.md)

**9 December 2026.** Qwen4-35B-A3B Q4 recovered 9/9 facts and 8/8 grounded citations from six instruction files. Qwen3.5-9B Q4 recovered the same facts in 346 seconds, with one citation error. Replaying two real Continue requests showed that keeping only the read and edit tools removed 1,125 input tokens from each. The real saved edit is the next test. The campaign now covers **38 observed model identities, 1,351 configurations and 1,203 sealed attempts**. [Rankings, hardware and run order](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md) · [Eleven article reviews](articles.md#9-december-2026--eleven-articles-on-local-coding) · [Configuration tables](reports/2026-12-09-experiment-tables-research-and-editor-v1/index.md)

**7 December update.** The campaign has **37 model identities with observed responses** and **1,232 configurations** in the canonical ledger. Gemma 3 12B returned both exact English and Hindi literals on CPU. Increasing the residency ceiling shortened the Hindi request from **34.516 to 8.985 s** with the same 528 MiB KV allocation. Dory 4B passed all 34 frozen Python checks, exposed a separate NaN defect, and received four exact Continue attachments. [Gemma results](docs/tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md) · [Dory results](docs/tasks/2026-12-07-dory-4b/dory-4b-q5.md) · [Current matrix](docs/experiment-matrix.md)

**6 December:** [Qwen4-35B-A3B Q4_K_M](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) verified all 32.90 GB and answered both requests. First visible text took 17.44 s in a cold slot and 8.03 s on repeat, after an 11.02 s startup. CPU cache and state allocated 163.09 MiB at 4K. The model read all six files. The extended workflow clipped its visible JSON after 986.64 s, and the first coding answer clipped inside a Python statement after 647.97 s. The matched coding retry finished with a larger output cap. The fenced answer failed the source-only contract. Its unchanged inner code passed 34/34 behavior checks in a separate diagnostic permitting the standard-library `numbers` import. The 1K context replay passed exact facts, citations, the middle edit and the omission check. A 512-token reasoning ceiling completed the file workflow in 13 min 52 s with 9/9 facts and 8/8 grounded citations. The 1K f16 placement pair preserved all four exact finals. Offload brought the cold/repeat requests to 233.03/48.44 s. All four cache settings preserved the same four finals. Mixed q8_0 was fastest on the 1K cases and reduced the 4K KV arenas from 100 to 53.12 MiB. Coverage is 31 observed identities of 54 targets. [Matched file evidence](reports/2026-12-06-qwen4-35b-q4-experts4-file1200-reasoning512.json)

**Next experiment, 5 December:** [Qwen4 comparison plan](docs/tasks/2026-12-05-qwen4-35b-plan/plan.md). The exact 32.90 GB Q4 release is verified and queued for the Windows RTX 3080. The plan includes the Flash-Next comparison, a Bonsai 2.5 follow-up and the exact Gemma stopping point. This preserves the planning-stage schedule. Execution resumed on 6 December.

Latest finite cache result: [Qwen3-8B GPUq4/29K replay](reports/2026-12-05-qwen3-8b-q4-ws4p5-gpuq4kv-context29k-replay.json)
passes exact supplied facts/citations, middle update and omission checks.
Cold/repeat46.406/3.343s versus CPUq8 469.890/56.469s; both cache precision and
placement differ. Native cache1296MiB GPU, private peak6.4605GiB, WS4.5GiB;
this does not resolve actual-file/coding failures or prove128K retention.
The [finite disposition](reports/2026-12-05-qwen3-8b-final-disposition.json)
binds28condition reports; both Q4/Q6 weights are now
[exact-file retired](reports/2026-12-05-qwen3-8b-retirement.json).
The canonical ledger has1009configurations/861seals/228columns.

**Gemma return point:** [Gemma3-4B QAT Q4_0](docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md)
now also has a [GPU/RAM-KV comparison](reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-hi-and-context.json):
the same supplied1K answer drops70.672→6.422s, with the same formatting failure.
Default file tools are [unsupported in its tested template](reports/2026-12-05-gemma3-4b-qat-default-tools-render-only.json).
CPU coding fails whole contracts: TTL4/34, JS3/8, SQL0/20; the separate unchanged
inner SQL also fails0/20. The separately generated
[GPU coding subset](docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md)
gives TTL4/34 in7.844s, JS4/8 in4.594s and SQL0/20wrapper errors in3.828s;
all raw formats fail. Backend and cap2versus7GiB differ, and coding answers
are not identical despite T0/seed73. No pooled full12 or quality promotion.
[PTQ Q6 CPU4K now delivers](reports/2026-12-05-gemma3-4b-ptq-q6-cpu4k-hi-and-context.json)
hi6.671s and the1030-token answer67.390s; its JSON fence still fails canonical
format, with7facts/6maps only in the separate unchanged-inner diagnostic.
Own119.53125MiB RAM cache/WS4/2GiB process AND Job are measured; QAT/PTQ
lineage, vocabulary and WS budgets differ, so this is no pure quant upgrade.
Q6 coding/editor checks remain pending and add0identities. No replacement is promoted. The earlier first
protocol checkpoint below retains its narrower cutoff.

Gemma's first protocol
has a [sealed own CPU4K result](reports/2026-12-05-gemma3-4b-qat-cpu4k-hi-and-context.json): hi4.125s;1030token
supplied answer70.672s. Fenced JSON fails strict format; unchanged inner
diagnostic7/7facts6/6maps is separate. Positive CPU9module proof,
119.53125MiB allocated cache; no actual-file/code/editor/long-context
credit. Coverage30observed/52targets/22unobserved/0expanded-complete;
canonical ledger1009configs/861seals remains unchanged. No promotion.

**Previous finite candidate:** [Qwen3-8B Q4_K_M](docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md),
response-observed29of52;23unobserved and zero expanded checklists complete.
Six real file reads yield5/9facts/3of8grounded; readable inner tool JSON improves
that to7/9/5of8 and fixes Hindi/cache text, but precedence still fails.
GPU OFF coding gives ten numeric task failures, CSV output limit and JS pool
unscored; no pooled full12. Separate native-ON TTL passes34/34 in66.796s;
a matched2048thinking-block cap gives5/34 in24.906s. Format still fails.
Q6 CPU16K greeting takes57.5s under WS5.5. The later
[Q6 GPU28/OFF test](reports/2026-12-05-qwen3-8b-q6-gpu28-hi-and-ttl.json)
answers hi in1.563s but its unchanged TTL cache passes only4/34checks in36.687s;
it discards stored values and returns expiry timestamps. Higher precision alone
does not guarantee correct code. The separate [Q6 native-ON followup](reports/2026-12-05-qwen3-8b-q6-gpu28-native-on-ttl.json)
passes34/34 in782.953s, with fenced-source format failure. Q4ON passes the same
checks in66.796s; these are different placements/profiles, not a causal quant ranking.
The matrix now contains1009configurations/861seals across105groups;
the combined finite follow-up is adopted. Distinct coverage
remains29observed/52targets/0expanded-complete.
Normal Continue visibly returns READY in42.062s main wire. A fresh
[file check](reports/2026-12-05-qwen3-8b-q4-normal-editor-i02-loop.json)
loops through four of six required files without a final before its475s
cancellation. The later [normal Chat/code/save/probe diagnostic](reports/2026-12-05-qwen3-8b-q4-normal-editor-d-code-and-freshness.json)
saves the exact returned code and recovers current/earlier probe values, but
the client's actual request loses Python indentation. Its1/6code result is
input-confounded, with no clean model ranking or autonomous-edit credit.
Actual q8 capacities include
CPU16K1224MiB/GPU12K918MiB; physical growth is unmeasured. No promotion.

New [GPU1K replay](reports/2026-12-05-qwen3-8b-q4-gpu-context1k-replay.json)
passes strict7/7facts6/6maps on cold/repeat/edited input and answers UNKNOWN
when history is omitted. Cached tokens3/1021/14/0 demonstrate process-local
reuse, not long-context or persistent memory. [Indic8](reports/2026-12-05-qwen3-8b-q4-gpu-indic8.json)
delivers8answers:3/6strict contracts,5/8JSON; separate decoded code9/9 and
Codex translation6/6do not supply an all-eight score. Actual editor file routing
still fails. [Actual4118token GPU replay](reports/2026-12-05-qwen3-8b-q4-gpu-context4k-replay.json)
also passes three strict7/7facts6/6maps variants, with cached4117tokens on
repeat and1963before the middle edit. Allocated918MiB KV is distinct from
physical occupancy. The canonical ledger now has1009configurations/861seals;
the combined follow-up is adopted. Coverage stays29/52/0.

**Previous reviewed candidate:** [Phi-4-mini Q4/Q6/Q8](docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md).
Its nine report areas retain failed/untried conditions; inactive Q6/Q8 were
exact-file retired. Q4 reference,evidence and runtime pins remain preserved.

**Earlier candidate checkpoint:** [LFM2.5-1.2B Instruct Q6](docs/tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md)
is response-observed identity **27 of 52** (25 unobserved; no expanded checklist
complete). CPU greeting takes 0.797s; a 1,001-token inline question returns all
seven facts but only four of six exact citations, with two citation-type errors.
The [actual-file and coding screens](reports/2026-12-04-lfm25-12b-q6-hard1g-baseline-actions.json)
now show zero file reads with a false read claim, TTL 4/34 checks and JavaScript
merge 0/8. The publisher template fixes structured history rendering but its
unchanged file question still makes no reads; the
[separate template report](reports/2026-12-04-lfm25-12b-q6-publisher-template-file.json)
preserves both attempts.
The [remaining ten coding questions](reports/2026-12-04-lfm25-12b-q6-remaining-ten-coding.json)
all fail their whole contracts; malformed two-file JSON reaches only1of15checks.
The [context replay](reports/2026-12-04-lfm25-12b-q6-context1k-replay.json)
retains supplied facts and the middle edit but reuses0tokens and fails citations.
[Strict Hindi checks](reports/2026-12-04-lfm25-12b-q6-indic-six.json) pass0/6;
five format failures retain ungraded/null semantics. These twelve separately
bounded coding answers are not a matched full12 score. The [normal editor attempt](reports/2026-12-04-lfm25-12b-q6-normal-frontend-failure.json)
verifies selection and read-tool settings, then fails backend qualification before
a model prompt; greeting, code edit and freshness remain untried, quality null.
Its publisher advises
against programming, so this is an architecture control, not a recommendation.
The earlier checkpoint below records its original counts.

**Earlier protocol checkpoint:**26distinct models had produced responses out of52planned
identities;26remain unobserved and0expanded checklists are complete.
[Granite H-Tiny Q4](docs/tasks/2026-12-04-granite/2026-12-04-granite-h-tiny-v0.13.10.md)
completes a bounded CPU greeting/1K protocol, with7/7facts and4/6source mappings.
Coding, actual files and live VSCode remain unqualified. The original0.6B
CPU16K context control demonstrates prefix reuse but has format/citation defects;
its separate TTL/merge screen fails (definition-time NameError and0/8merge
checks). No new production recommendation. The current matrix records752configurations/
617sealed attempts across103groups after the separate coding/protocol/actions,
48-row M46 follow-up and two-row normal-frontend appends,
with every older row and seal kept. Distinct-model coverage remains27/52.

The original0.6B normal VS Code frontend was opened, inspected and closed normally.
Its [settled capacity check](reports/2026-12-04-qwen3-06b-q8-cpu-subset16k-frontend-capacity.json)
refused native loading at1.584GiB available Windows commit versus3.5GiB required.
No editor model request, code edit or freshness pass is claimed from that run.

**Earlier measured model:** [Qwen3.5-0.8B Q8](docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md)
is response-observed identity24. Its separate CPU0/16K/CPUq8KV profile answers
hi in0.719s and retains7/7inline facts, but the actual-file probe makes0reads
while claiming6. Full12 yields8graded whole failures,3truncated/null answers
and1sandbox-heap/null outcome; no full12 total or promotion. CPU qualifier
peaks are1.240GiB working set/0.842GiB private,not uniquely occupied model/KV
memory. GPU admission and later editor preflight refusals remain separate.
Your apps stay open. That dated M27 comparison precedes the Granite result above.

**Previous response-observed candidate:** [Qwen3.5-2B Q6](docs/tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md)
is response-observed identity23. Bare hi takes0.266s; supplied1K facts pass,
but literal citations fail. The actual-file run reads6/6sources, with7/9facts
and0/8per-field citations. Coding delivers11of12answers: ten scored tasks fail
their whole contracts, one import-screened source and one truncated answer stay
null. There is no full12score. Indic strict contracts pass1/6. This compact
apps-open configuration is not an intelligence upgrade or production selection.
Both tested2B weights are now [exact-file retired](reports/2026-12-04-qwen35-2b-artifact-retirement.json)
after the finite report/checklist review; incomplete coverage and all evidence
remain recorded. It is not a currently running endpoint.

Actual normal Continue displays READY. Its file turn repeatedly reads one host
file, then outgoing requests lose every user message and native Jinja returns500.
A fresh coding prelude asks for a home-relative path outside the synthetic
workspace; that read is not accepted, so edits/freshness remain unrun. Dedicated
native/frontend stop normally. The separate12K supplied-context report is sealed:
all7facts survive, exact citations fail and repeated prompts reprocess the input.
The separate nativeON contrast now preserves the same file-fact/citation defects
in50.141s versus10.953s with thinking off. Its reviewed TTL code passes0/34checks;
merge remains output-limited without final code, including a separate8192-output
diagnostic. These incomplete answers stay unscored. The separate
[Q8 screen](reports/2026-12-04-qwen35-2b-q8-hi-context1k-file.json) loads and
answers hi in0.203s, but reads0files while claiming6. Its selected unchanged
coding answers pass0/34TTL and3/8merge checks; no whole pass or full12score.
Q8 retains supplied1K/12K facts but still fails literal citations. Vision and
further optional placements remain untried. CPUq8KV102MiB
and one recurrent row19.265625MiB are capacities, not measured physical growth.

The separate two-checkpoint control now restores identical1K/12K inputs:
1025/12252tokens reused. At12K, native prefill is17.91s cold and43ms on repeat;
middle edits still reprocess and literal citations remain wrong. Native logs
report19.266MiB per saved recurrent state. This helps reuse, without increasing
context capacity or proving physical KVgrowth. Its [1K](reports/2026-12-04-qwen35-2b-q6-cp2-context1k.json) and
[12K](reports/2026-12-04-qwen35-2b-q6-cp2-context12k.json) exports are sealed.

The preceding [Coder7 record](docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md)
retains0/12whole coding passes, separate FIM6/11behavior groups and its genuine
RAM admission refusals. Its failed/unrun configurations remain visible.

**Earlier live editor check (4 December):** [Qwen3-4B-Instruct-2507 Q6](docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
now runs in normal Continue using a separately admitted partial-GPU/CPU-KV
profile. It answers the six-file question correctly in 229.628s but misses the
required list order. Its coding plan skips the linked instruction sources,
so actual editing and changed-file recovery remain untried after the failed
prerequisite. The native server and dedicated editor stop normally; no new
monitored event. This is evidence of integration and specific limitations,
not a production recommendation. That check preceded Coder7 and Qwen3.5-2B.

The [configuration matrix](docs/experiment-matrix.md) now records 649
configurations and 514 sealed attempts across 101 artifact/configuration groups;
24 distinct trained identities have published response evidence, and zero expanded
model checklists are complete. Older dated counts below are historical. The
[M28 baseline append](reports/2026-12-04-experiment-tables-m28-off-v1/index.md)
adds96 configurations/94 seals while preserving all506 previous configurations,
373 seals, candidate headers and80 references. Two untried editor checks have
no measured seals. The [later ON/CP2/Q8 append](reports/2026-12-04-experiment-tables-m28-tuning-v1/index.md)
adds46 rows/seals, preserving every earlier602 row/467 seal and all99 candidate
headers. These precision/settings rows add no trained identities. Registry
counts and configuration coverage are separate; M27's initial refusal append
is pending and supplies no response credit.

**Earlier checkpoint (4December IST):** [Thinking2507 Q6](docs/tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md)
is observed identity21. Hi completes2.375s, but uncapped2048/8192 coding has no
final; a512reasoning-block cap returns TTL4/34 and merge5/8, both whole failures.
LaterGPU10/CPU-KV with publisher sampling finishes a cold1K answer in288.813s,
but repeat deadlines601.906s; edit/omission unrun, own editor prerequisite fails.
Measured GPU weights1015.07MiB/CPU q8KV1224MiB; no promotion or physical-KV-growth claim.
The [Instruct CPU/RAM16K control](reports/2026-12-04-qwen3-instruct2507-q6-cpu16k-qualification.json)
correctly handles all four1K context variants; q8KV allocation1224MiB stays
separate from cached tokens and process memory. Normal VS Code settles, then
CPU admission rejects8.857GiB RAM<9.25 before any prompt.21observed identities,
0expanded-complete,51targets;440configs/313ledgerseals after the finite follow-up
append. Newest InstructGPU10/UI rows remain pending. No promotion; earlier dated counts below are history.

**Latest measured model (4December IST):** [Qwen3-4B-Instruct-2507 Q6](docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
is the20th actual inference identity. GPU37/q8KV16K answers hi in0.188s stream,
retrieves7/7facts and6/6citations across1K/12K cold/reuse/edit controls, but reads
only3/6required files and passes0/12whole coding tasks after isolated grading.
Near-passes include DAG63/64 and strictTS25/26; do not treat them as correct code.
Six reports/checklist retain bugs and unrun arms; actual normal VS Code opens,
but paired native start rejects6.192GiBcommit<7.5 before any prompt. No UI score.
20observed/0expanded-complete/51roster targets; ledger412configs/290seals now
includes the1.7B OFF and4B-Instruct baselines; newerON/editor rows remain pending.
No promotion.

**Latest dense control (4 December IST):** [original Qwen3-1.7B Q6](docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md)
completes all12frozen coding answers but passes0whole tasks after isolation with
thinkingOFF. It reads6/6instruction sources yet returns4/9facts and1/8grounded
citations. All seven supplied facts survive12302input tokens; exact citations
remain inconsistent. Native thinking now uses all2048tokens without final code
on every one of12tasks; all stay unscored. Normal VS Code opens but native load
fails the unchanged commit gate before any prompt. Request512cap now delivers
10complete answers:9numeric isolated failures,2output limits and1missing grader
output keep the full12score null. [Cap report](reports/2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json).
Next4B-Instruct2507 GPU16K admission rejects7.439GiBcommit<7.5 before load;
a separate smaller-cache diagnostic is under review. Counts:
19observed trained identities,0expanded-complete,51source-pinned candidates.
The configuration ledger remains361configs/239seals pending newer dense/editor
row append. No promotion. Older checkpoint counts below are historical.

**Latest GPU/editor findings (4 December IST):** full-GPU Qwen3.5-4B Q6
finishes the selected TTL implementation in14.640s and passes34/34 isolated
checks. Intervals67/105 and merge4/8 still fail; the worker pool reaches its
2048-token output limit and stays unscored. The [fresh full12](reports/2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json)
now finishes: one complete task passes, nine fail, two remain unscored.
Normal Continue delivers READY, but both file-navigation workflows loop on
`.clau` and are cancelled early without final answers. Short literal-copy and
forced-tool controls preserve complete paths; the cause is not isolated.
Actual editing/freshness remains unrun because source discovery did not finish.
See the [model record](docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md),
[live editor evidence](reports/2026-12-03-qwen35-4b-q6-cpu16-live-ide.json)
and [GPU screen](reports/2026-12-03-qwen35-4b-q6-gpu33-cpu4-qualification-coding.json).
The coverage ledger now has96groups/361configurations/239sealed attempts,
153metrics/227columns;18trained identities and0expanded-complete. No promotion.

**Latest thinking comparison:** Qwen3.5-4B Q6 CPU4K nativeON/request512
delivers both selected answers but fails both whole tasks (TTL13/34checks,
merge3/8). Uncapped delivers TTL13/34 in258.500s; merge consumes2048output
without final text in451.734s and remains unscored. The actual stopped native
log shows512-budget activation/exhaustion; more thinking did not repair these
implementations. [512 receipt](reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-cap512-ttlmerge.json),
[uncapped receipt](reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-uncapped-ttlmerge.json).
Actual normal Continue now visibly returns READY on4B/16K/OFF (own wire17.719s,
550input/2output). File workflows are interrupted; edit/freshness checks remain pending; no model promotion
or completed checklist is claimed.

**Latest compact control:** [Qwen3.5-4B Q6](docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md)
answers CPU4K hi in3.406/3.438s. Its actual-file task reads6/6sources but returns
7/9facts and6/8grounded fact/citation pairs; Indic4/6strict,JSON6/8, isolated
codefix7/9. This is18observed trained identities, with0expanded checklists
complete. Its common screen grades intervals72/105, TTL5/34 and merge4/8;
pool is output-limited and unscored. The subsequent original-order full12 run
has ten complete whole-task failures and two output-limited, unscored answers.
The [CPU16K context attempt](reports/2026-12-03-qwen35-4b-q6-cpu16-context.json)
now stops with nine complete cases, an8K-repeat deadline and six unrun cases.
Seven JSON-bearing answers each preserve7/7typed facts but fail all six exact
citation mappings because they prefix paths with `File: `. Both tested edits
and omitted-history honesty pass.8Kcold takes592.453s; all cache counters are0.
The separately stopped GPU2/4K greeting takes6.547/5.235s, slower than CPU4K;
its selected coding comparison now fails both whole tasks (TTL14/34checks,
merge4/8). The newer full-GPU and real VS Code observations are above.
Older counts and prepared-only
wording below describe prior checkpoints. The latest published coverage ledger
records96groups/346configurations/224sealed attempts/153metrics across227columns,
preserving all213prior seals and329prior configuration dictionaries.

**3 December 2026: expanded campaign in progress.** Start with the
[living plan and checklist](docs/tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md),
[configuration matrix](docs/experiment-matrix.md), and [article review](research/reviews/2026-12-02-articles.md).
The ledger preserves all 80 historical scorecard records, the 36 Nov10 coverage
groups and newly verified candidates. New metrics default to `not-tried`; a
download, capacity estimate or retired artifact is not a completed benchmark.

Flint's previously collected native72K answers are now reviewed: TS6/6, SQL6/6,
history8/8, ten passing completed coding implementations, one async-pool bug and
one output-limited CSV answer. Its router is incomplete, so there is no complete
new composite. Three reported weights were retired, freeing **47,605,385,760 bytes**;
pins and evidence remain in the [retirement receipt](reports/2026-12-02-model-retirement.json).
No production model is selected or running. The [Qwen3.5-9B record](docs/tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md)
now reports4-second greetings,6/6actual source reads,9/9typed facts and7/8grounded
citations in346.110s. Its Indic screen scores4/6frozen deterministic contracts
(one punctuation ambiguity),7/8strict JSON and9/9isolated code-fix vectors.
The first common-coding attempt was rejected before loading at6.634GiB available
RAM/2.343GiB commit. A later admitted four-question screen completes three:
TTL passes34/34 isolated checks, merge fails4/8, intervals is output-limited,
and the frozen pool grader produces no score. A separate diagnostic finds two
pool defects. The CPU0/16K first1K input control returns all facts and citations
correctly, including an edit and honest UNKNOWN; it does not prove16K retention.
Actual Continue returns READY in62.437s with1088input tokens. File/edit/freshness
integration remains pending; this greeting is distinct from the bare API check.
The separate CPU0/16K thinking pair now preserves off-mode TTL4/34 and
merge4/8 beside on-mode output exhaustion: both ON cases consume2048tokens
without delivered code, in931.859/867.312s. Those ON behavior grades stay null.
Q5 is verified on physical E:; matched precision and resident-cap tests follow
fresh resource admission. No new model is promoted by these partial results.

The [fifty-model campaign](docs/model-research/2026-12-03/fifty-model-campaign.md)
now also has a measured [Qwen9 reasoning-cap continuation](reports/2026-12-03-qwen35-9b-q4-cpu16-cap512-ttlmerge.json):
nativeON/512per-block/4096total returns TTL in442.656s, passing34/34checks;
merge389.782s still fails4/8. Both finish normally, unlike olderON2048
no-final cases. The larger total allowance is a changed factor; the matched
unrestricted arm follows. The matched1024 arm now passesTTL34/34 and fails
merge5/8 in560.750/543.016s, versus512's442.656/389.782s; both selected-two
whole-task subtotals are1/2. See the [1024-cap receipt](reports/2026-12-03-qwen35-9b-q4-cpu16-cap1024-ttlmerge.json)
and the model report's desktop-load confound. No full coding or editor
recommendation follows.

The campaign
tracks distinct trained checkpoints separately from quantization and tuning rows.
Its current roster has18identities with actual inference evidence and50pinned
targets; it does not claim18complete expanded checklists. Reports must retain
failed, incomplete, unsupported and untried cells before exact-file retirement.
The next compact candidate, [Qwen3.5-4B Q6](docs/model-research/2026-12-03/qwen35-4b-q6-plan.md),
has an independently reviewed source graph and verified physical-E weights;
its first native results are above. This is a4B Qwen3.5 checkpoint, not a local Qwen4 release.
The [Dhir2B Q4/Q8 report](docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md)
records fast CPU greetings but limited accuracy: Q4/Q8 pass2/6 and3/6 strict Indic
contracts, both code fixes pass5/9 independent vectors, and strict JSON falls
from5/8 to4/8 at Q8. This small sample does not show a uniform precision win.
GPU, actual file-tool and context controls remain separately identified.
The actual-file pair is now reported: Q4 completes with incorrect source use;
Q8 reads all required files but exhausts4K context unfinished. Later controlled
context runs complete1K/f16 and1K/4K/8K inputs with16K/q8 KV. Prompt reuse reduces
8K first-text latency459.875→0.344s, but source/format defects persist;12Kcold
times out during prefill at600s and remains unscored. The first context admission
rejection and tokenizer-harness stop remain preserved as separate attempts.
The separate four-task coding screen completes for both quants, with0/4 whole
task passes in isolated checks; higher precision improves intervals and regresses
pool/merge behavior. The [reusable grading workflow](experiments/coding/README.md)
preserves source review, isolation and individual check denominators.
The pinned CUDA build now passes device qualification. Matched Q4 greetings
take0.953/0.875s on CPU and0.109/0.078s on GPU (cold/repeat), but the GPU
coding screen still passes0/4whole tasks. Its eight Indic answers complete in
0.422–0.531s with2/6strict contracts. Speed has not repaired accuracy.
Q8 GPU answers both greetings, then stops below1GiB available Windows commit;
it is unqualified despite those completed answers. Raised admission gates are
recorded as separate pending controls. See the
[greeting receipt](reports/2026-12-03-dhir-cpu-gpu-greetings.json),
[GPU coding receipt](reports/2026-12-03-dhir-q4-gpu-common-coding.json), and
[GPU Indic receipt](reports/2026-12-03-dhir-q4-gpu-indic.json).
Dhir5B MoE Q4 passes CPU4K qualification and the small supplied-context check:
all seven facts and six citations are correct, including an edited fact. Its
actual-file workflow reads only one of six required sources and gets one of nine
facts right. Three completed coding answers fail their behavior checks; the
fourth remains screened in the frozen grader and separately fails JavaScript
compilation. See the [Dhir5B report](docs/tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md).
Disabling CPU weight repacking reduces sampled greeting private memory from
2.134 to0.399GiB. The matched no-repack16K context controls now show a tradeoff:
f16 completes all12 variants at approximately1K/4K/8K actual input, with correct
supplied facts, citations, edited facts and omitted-history responses. q8 KV
reduces logged attention-cache allocation from1120 to595MiB, but completes only
the eight1K/4K variants;8K cold prefill reaches the600second deadline, leaving
that answer unscored and three variants unrun. These synthetic inline checks do
not establish actual file discovery, physical KV growth or full16K retention.
This is not a production recommendation. The isolated Flint CPU runtime is installed
but not native-qualified; its vocabulary/estimator stages remain pending.
Later dated evidence supersedes
historical “active” or “keep selected” statements below.

The [release review](research/releases/2026-12-02-candidate-verification.md) covers
Qwen4, Chariot, Dhir, Sarvam, BharatGen and Inkling. Verified hosted releases and
tokenizer-only repositories do not count as downloadable local models. HotRod's
I/O improvements and approximate expert substitution get separate test arms.

To inspect or extend the portable coverage ledger, use [this guide](docs/experiment-ledger.md).
Its bounded, hash-verified parts record301configuration rows,186sealed attempts,
143metrics and32setting dimensions at this checkpoint, alongside artifact lifecycle.
The [current tables](reports/2026-12-03-experiment-tables-qwen4-first-results-v1/index.md)
retain all217columns in bounded Markdown/CSV pages; earlier views remain historical.
The compact candidate's first greeting/file/Indic rows are imported with
incomplete behavior scores kept null. All182prior attempts,297configuration
dictionaries and80historical references are preserved.
It does not silently launch engines, delete weights or invent scores.

**10 November14:40IST: completed Gemma12 QAT72K/native-off profile:**
public **42/60**, private **13/36**, coding **5/12**. All suites finished and
were reviewed before isolated grading. This is one complete **extended**
configuration (descriptive composite47.39%), not a frozen1200 ranking or promotion.
The private answer called no file tools and falsely claimed linked sources read.
The code failures include nested merge, money rounding, both SQL tasks,
TypeScript and async scheduling. CSV passes the frozen120checks but fails three
separately recorded quoted-empty-field diagnostics. Existing32K off/on/capped
results remain separate. Flint's missing native72K public/coding collection is
now active on its previously measured private31/36 profile. GPU diagnosis remains
assigned to other agents; no hardware settings were changed.
[Complete evidence](reports/2026-11-10-gemma12-complete-off72.json).

**10 November daytime continuation:** the owner resumed model experiments while
other agents handle GPU incidents. The prior incident evidence stays intact.
Gemma12's native-off public suite completes **47/60**; an effective thinking-mode
mismatch was caught before scoring, and the launcher now rejects conflicting
CLI/template settings. Corrected native-off greetings take1.875/3.890seconds.
Isolated grading confirms TS validation and SQL migration failures. History
retains archive facts but misses the changed file below10Kinput, so more KV
capacity would not repair that failure. Native-on now completes TS5/6,
SQL0/6 and history5/8, but its router consumes16Koutput tokens without an
answer. A4096-token reasoning cap completes49/60 in2472.140s: Python39/40,
TS5/6,SQL0/6,history5/8. The cap restores a delivered router answer but does
not fix stale-file reads or the migration. Fresh three-suite collection now
uses one72K CPU-KV/native-off profile; no replacement is promoted.
[Reviewed results](reports/2026-11-10-gemma12-public-off.json); follow the
current experiment report below for the complete configuration and limits.

**10 November measured update; further GPU trials stopped:** renewed model/quantization/tuning work is
tracked in the [current experiment report](docs/tasks/2026-11-10-tuning/2026-11-10-tuning-v0.12.0.md).
A separately verified Strata0.1.59 native engine passes short Flash Q2 tests;
completed timing controls are [exported separately](reports/2026-11-10-flash-tuning.json)
from quality scores. Gemma4 12B QAT now has measured residency/greeting controls;
four merge answers pass isolated implementation checks, with formatting and
self-test defects kept separate. The standard llama Flash route is prepared,
not loaded. No replacement is promoted. The old failed configuration
and its incident below remain preserved. Downloads/launches now verify all
catalogued shards of a split GGUF, including their complete-set disk requirement.

A new [NVIDIA FECS error](reports/2026-11-10-flash-fecs-stop.md) during Flash's
resident3 greeting stopped the owned engine and the remaining queue. No new
reboot occurred; root cause is unresolved. The unrun controls are not results.

**9 November restart update:** Flash-Next Q2 / Strata 0.1.50's 64K
GPU-KV growth trial ended in a confirmed 0x116 NVIDIA timeout-recovery crash
at 10:10:57 IST. Its 8K/17K fact answers and allocation growth are observations;
the interrupted 33K case and unrun shrink/private audit have no score. The exact
configuration is quarantined, no engine is running, and production remains off.
See the [incident and configuration](reports/2026-11-09-flash-q2-gpu-restart.md).
This records workload association, not a proven parameter-level cause.

**9 November reconciliation:** start with [all models and individual reports](docs/models.md),
the [article claim/evidence table](articles.md), and the
[merged experiment record](docs/tasks/2026-11-09-merged-research/2026-11-09-merged-models-articles-and-experiments-v0.11.0.md).
Claude's higher-quant Flint results and newer preparation are preserved.
The b12069 side runtime now passes six tiny-model compatibility controls;
Flint's new extended private audit completes with25/36 in2h53m, despite reading
all15sources. Fifteen short performance controls now complete safely; tuned
microbatch/cache settings improve prefill, and a full-SWA control improves
middle-edit reuse with extra KV allocation and changed outputs. A native72K
file audit now completes31/36 in1h46m, including6/6isolated merge checks;
several settings changed together, so this is not a reasoning-only comparison.
No complete three-suite winner or fresh editor pass is claimed.

Flash-Next Q2 now passes static32K greetings in31.8/9.4seconds after a
separately recorded [Windows frontend correction](experiments/strata/windows-token-defaults.md).
The64K KV-growth diagnostic was interrupted by the GPU crash described above. See the
[static receipt](reports/2026-11-09-flash-q2-static-qualification.json);
greetings are not coding-quality evidence.


**26October article review:** seven supplied articles are reconciled with
primary sources and this PC's actual memory use in the
[new review](research/reviews/2026-10-26-qwen-articles.md). Flash-Next and dense27B
have separate updated model records. Plain greetings and extended accurate
coding now have separate timing criteria; the frozen20minute scorecard remains.
The coding collector requires`--extended-diagnostic` to use a larger deadline
(up to21600seconds) and records that distinct cohort. No new winner is implied.

27October preparation also adds an opt-in Strata process-identity check:
an engine exit/restart ends the experiment instead of silently continuing.
Its offline and harmless-process validation passed 9 November; the new Q2
static greeting qualification also passed. Long-context recall and coding
remain separate experiments.
See the [Strata experiment guide](experiments/strata/README.md).

Gemma26's apps-open6GiB-resident trial completes all12 coding answers with
**10 frozen task passes**. CSV and TypeScript fail; additional checks expose
TTL and worker-pool defects. Median completion is11m51s, with10.9/6.7second
plain greetings. This extended cohort is separate from earlier public/private
settings. [Measured coding report](reports/2026-10-26-gemma-resident6-coding.json)
and [model analysis](docs/tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md).

**24 October, v0.9.0 in progress:** higher Flint precision and missing Qwen /
other-model suite coverage are reopened. See the [active experiment record](docs/tasks/2026-10-24-precision-and-gaps/2026-10-24-precision-and-coverage-v0.9.0.md)
for research, capacity estimates and measured progress. Previous results below
remain unchanged; no new overall winner is declared.

**24 October, v0.8.0:** Claude's newer candidate results are
reconciled in the [current comparison](docs/model-comparison.md). Recursive
Flint was installed and tested: GPU KV delivers 39/40 on the public router,
29/36 on the private instruction audit and 11 completed coding passes of 12.
Two public workflows and coding CSV are incomplete; an extra TTL edge case
also fails. A separate larger-output history diagnostic passes 8/8. There is
no complete score or production replacement. Flint's tested weights are retired;
the evidence, separate runtime and reproducible installer remain.
[Standalone Flint report](docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md)
and [per-model reporting policy](docs/model-reporting.md). The older campaign
status below describes its dated experiment, not the current active phase.

**19 October: azllm / TurboQuant measured on 10 GB, with limits.** The article's
27B TQ3_4S main layers alone exceed this10GiB GPU. We tested the author's
separate llama.cpp-tq3 CPU/GPU route with the same weights; this does not
reproduce the207tok/s all-GPU headline. Six guarded probes give1.49-2.09tok/s;
MTP/DFlash acceptance does not translate into a large practical gain here.
The linked-file coding run is interrupted by an unexpected PC restart; a
corrected processor-cache hardware event is logged during startup. Remaining
inference tests and production restart are withheld. No new coding score or
replacement is claimed. [Experiment and current status](docs/tasks/2026-10-19-azllm/2026-10-19-azllm-and-turboquant-v0.7.0.md)
and [article review](research/reviews/2026-10-19-azllm.md).

**18 October: Strata on10GB.** The experimental fork completes all three
same-Qwen32K workflows faster in single runs, but its SQL migration fails where
the llama control passes. Keep the working llama128K setup. Full Flash-Next
IQ3_XXS also fits10GB with bounded RAM. Four coding attempts across no-draft,
MTP and larger-RAM profiles time out. RAM-backed128K KV works through51Kinput,
but its history workflow returns an empty final; two diagnostic replays recover
all facts. That recovery does not turn the original workflow into a pass.
[Full report](docs/tasks/2026-10-18-strata/2026-10-18-strata-on-10gb-v0.6.0.md)
· [Measurements](reports/2026-10-18-strata-qwen.json)
· [Reproduction](experiments/strata/README.md)
· [Public fork](https://github.com/paras-lehana/Strata/tree/experiment/qwen36-no-mtp).

**Find a local coding model that follows your project instructions, reads the
right files, and finishes useful work on your actual PC.**

This is a Windows + NVIDIA + llama.cpp research lab, with pinned downloads,
guarded launch profiles, public benchmark questions, and honest experiment
reports. It grew out of testing on an RTX 3080 10 GB / Ryzen 7 5800X / 64 GB RAM
PC with everyday applications left open. Other hardware needs its own profile.

**Last completed release: v0.8.0, Flint evaluation.** The TurboQuant restart and
its withheld follow-ups above describe the 19 October experiment. Flint's new
guarded trials have separate hardware and resource receipts.
The desktop control has since become a separate public project:
[LLM Tray](https://github.com/paras-lehana/llm-tray). It adds a compact tray
resource icon, hover details, pin/drag, customizable shortcuts/metrics and
llama.cpp/Ollama/custom-script profiles. The owner's installation uses it with
this lab's existing guarded launcher; model settings and30minute idle stay the
same. Its SSH guide covers remote workspaces. Full editor latency remains a
separate issue.

The owner installation now uses128K CPU KV with30minute native sleep. The new
[Windows widget](desktop/README.md) displays whole-device VRAM, GPU and RAM,
with click/AutoHotkey controls and notifications. Two accelerated idle/wake
cycles, an active-request check and actual widget/shortcut actions passed.
The real Copilot greeting eventually answered after~7m42s; this release does
not claim to fix that latency. [Measured lifecycle report](docs/tasks/2026-10-17-idle-widget/2026-10-17-idle-widget-v0.5.0.md)
and [128K integration evidence](docs/tasks/2026-10-17-context128-and-tool-budget/2026-10-17-context128-and-tool-budget-v0.4.2.md).

The following17October morning note is historical:
**17October Copilot follow-up:** the healthy server did not receive the owner's
failed greeting: Agent Host rejected static instructions/tool schemas first.
New-session Autopilot/Allow all defaults and a Qwen-only MCP exclusion are now
configured. Fresh UI verification is pending at the owner's request to continue
without editor typing. [Diagnosis and exact changes](docs/tasks/2026-10-17-copilot-context-defaults/2026-10-17-copilot-context-and-defaults-v0.4.1.md).

Start with the [complete14-artifact report](docs/tasks/2026-10-17-complete-model-inventory/2026-10-17-all-models-gemini-and-availability-v0.4.1.md)
for all attempted models, untested variants and reasons, pros/cons, the Gemini
summary and the current availability policy. The historical sections below
preserve their original dates and configuration scope.
The owner now accepts slower tests for Coder-Next 80B, dense Gemma31 and QwenQ6;
see the [new task record](docs/tasks/2026-10-16-memory-and-candidate-expansion/2026-10-16-memory-context-and-expanded-model-tests-v0.4.0.md).
The completed comparison retains Qwen3.6 Q4; mapped apps-open settings are
recommended from benchmarks, with new editor validation still separate. Follow the
[live campaign evidence](reports/2026-10-15-campaign.md). Repeated coding,
long-document, changed-file and actual-instruction tests now cover Qwen,
Gemma, GLM, Kimi and Qwen Coder. A working Qwen profile is selected and its
production API/tool calls pass. Copilot and Continue now complete actual greeting,
file-read and changed-file/history probes. Both still miss Python-specific
instruction routing; integration success is not answer-quality certification.
[Editor evidence](reports/2026-10-15-editor-results.json).
Clean-machine installation remains unvalidated.

At11:11IST on17October, the mapped Q4 endpoint is running under configuration2.1;
the explicit launcher returns while its monitored process stays alive. Editor
alias/settings remain unchanged. Native greeting13.125s and a two-file API
round trip69.484s completed; all requested values were correct, but the response
added unwanted JSON fences. IPv4, localhost andIPv6 checks pass. This is API
validation, not a fresh Copilot/Continue UI pass. See the
[availability receipt](reports/2026-10-17-availability.json) and
[profile](profiles/qwen36-mapped-editor64.json). It requires the explicitly
identified isolated runtime, not the stock release. No boot autostart is enabled.

**New memory result:** Qwen Q4 completed a 119,943-token recall prompt in 12m13s
with all KV on CPU, or 10m10s with default GPU/CPU placement. Both recovered the
facts but added unwanted Markdown fences. At 128K, attention KV reserves 1.33 GiB
at load; it does not grow by tens of GiB as the prompt fills. The follow-up
reused history; omitting history removed access to those facts. See the
[measured comparison and limits](docs/tasks/2026-10-16-memory-and-candidate-expansion/2026-10-16-memory-context-and-expanded-model-tests-v0.4.0.md).
The [memory guide](docs/memory-and-context.md#gpu-counter-limits) also explains
why process GPU counters cannot be summed as exclusive physical VRAM.

**80B follow-up:** Coder-Next Q4 now loads using an isolated Windows prefetch
opt-out. Public Python passes6/6, TypeScript4/6, SQL fails, and the history retry
passes. The actual-instruction audit repeats unavailable paths and reaches its
16-tool-turn limit after67m55s without a final answer; it has no private quality
score and is not promoted. Dense Gemma31 uses3.175GiB CPU KV and5.648GiB
dedicated VRAM. Its isolated public Python passes6/6, TypeScript5/6 and SQLite
fails on foreign keys; its10K history check passes in33m49s. Its private audit
scores26/36 in2h00m34s, including a correct6/6 merge helper but incomplete
instructions and inaccurate read accounting. It is not promoted. A template
change may improve history-prefix reuse, but its
inference benefit remains untested.
The32K dense placement pair improves short generation but leaves8K latency
about7.7minutes. Moving525MiB KV ontoGPU leaves short latency unchanged and
the longer follow-up stops below the400MiB free-VRAM floor, unscored.
[Placement evidence](reports/2026-10-16-dense-placement.json).
Qwen Q6 is reviewed: three Python implementations pass 6/6 each, TypeScript
passes 5/6 and SQLite fails foreign-key enforcement. Its actual-instruction
audit scores 28/36 in 35 minutes, including a mutable-alias bug. Both history
cases pass. The larger
case reaches 51,411 input tokens and takes 54m57s overall, while its cached
changed-file follow-up takes about49s. Matched Q4 completes three Python6/6,
TS5/6 and the same SQL failure; its large history passes in12m04s with a54s cached
follow-up. Its private audit scores31/36 in11m40s. Additional checks reveal
local-key loss and nested aliases in both private helpers, outside those frozen
scores. Keep Q4; Q6 did not demonstrate an improvement. [Matched precision evidence](reports/2026-10-17-qwen-precision.json). Their
[six-task public plan](reports/2026-10-16-qwen-precision-plan.json) is published
before collection. [Dense loading evidence](reports/2026-10-16-gemma31.json).

## Start here

| I want to… | Read / run |
|---|---|
| Install and try a model | [Windows walkthrough](docs/setup.md) |
| Understand which model to try | [Shortlist and exact links](docs/models.md) |
| Know which coding tasks need extra checking | [Measured use cases and limitations](docs/coding-use-cases.md) |
| See what actually worked | [Current campaign](reports/2026-10-15-campaign.md), [placement experiment](reports/2026-10-14-placement.md), [historical results](reports/2026-10-14-findings.md) |
| Share the campaign outcome | [Forwardable task report](docs/tasks/2026-10-15-autonomous-model-campaign/2026-10-15-model-comparison-and-editor-validation-v0.3.9.md) |
| Understand RAM, VRAM and KV cache | [Memory guide](docs/memory-and-context.md) |
| Free memory and toggle the model | [Native Windows widget and idle sleep](desktop/README.md) |
| Connect VS Code | [Editor guide](docs/editors.md) |
| Compare models fairly | [Run a comparison](docs/run-a-comparison.md), [methodology](docs/methodology.md), [questions](benchmarks/questions/router-v1.txt), [rubric](benchmarks/rubrics/router-v1.md) |
| Check generated code | [Optional isolated grading](docs/grading.md) |
| Read the supplied research | [Original research](research/raw/2026-10-14-gemini/README.md), [critical review](research/reviews/2026-10-14-gemini.md) |
| See what comes next | [Experiment plan](docs/next-experiments.md) |

## Quick start

Requires Windows 11, a CUDA-compatible NVIDIA driver, Git and Python 3.11+.
The lab's Python tools use the standard library; no pip installation is needed.
For this workstation, clone and keep every downloaded artifact under `E:\llm`:

```powershell
git clone https://github.com/paras-lehana/local-coding-lab.git E:\llm\local-coding-lab
cd E:\llm\local-coding-lab
python lab.py doctor
python lab.py list
# Preview only: does not download or start inference.
.\scripts\setup.ps1 -Model gemma4-26b-qat
# After reviewing the model license, disk space and memory requirements:
.\scripts\setup.ps1 -Model gemma4-26b-qat -Apply
```

Use `-Python E:\llm\python\Scripts\python.exe` if Python is not on PATH.
Use `-DataDir E:\llm\lab-data` to choose another data directory. Otherwise
downloads go to ignored `local-data/` inside the clone. Existing installations,
models and editor settings are never overwritten. The runtime is pinned to
**b11562 / CUDA 12.4**, including its CUDA DLL bundle; this is a reproducibility
choice, not a claim that it is the latest or best build.

The [setup guide](docs/setup.md) continues through explicit server start, health
checks, benchmark collection, and stopping. Installation does not start a model.
Gemma's Python checks pass. Its unrestricted 64K follow-up also passes all six
SQL groups and five of six TypeScript groups, but its capped actual-instruction
audit misses files and produces a different merge bug. It is not a demonstrated
upgrade across the full workflow or real editors. Follow the evidence above.

## What the evidence says

- On router-v1, Qwen's alternative GPU/CPU placement finished in **3m25s versus
  9m36s**, at **23.7 versus 13.3 generation tok/s**. Both implementations passed
  the independent behavior checks; its generated tests scored 6/7 versus 7/7.
  Process RAM rose from 17.18 to 19.76 GiB. One pair does not establish quality
  superiority or long-context reliability. [Full results and limits](reports/2026-10-14-placement.md).
- Qwen3.6-35B-A3B UD-Q4_K_M is the current measured reference. An older profile
  completed the private instruction/code audit at **31/36 in 14m24s**, with bugs.
- A short follow-up produced **3/7, 5/7 and 7/7** code checks with different
  thinking budgets. The 7/7 run also changed placement/context and still made
  instruction/citation mistakes. This is not a clean reasoning ranking.
- The previous dense Qwen3.8 setup missed the **20-minute whole-prompt limit**.
  That rejects the tested setup, not every possible dense model.
- Recent memory pressure stopped inference twice. Today's free memory must be
  checked; installed RAM and yesterday's fit are insufficient.

**15 October historical selection:** Qwen3.6 UD-Q4 with the
[`qwen36-instructions-64k`](profiles/qwen36-instructions-64k.json) profile:
30GPU layers,34CPU expert blocks,64K q8 KV and native thinking. It uses about
5.38GiB dedicatedVRAM and peaks at18.09GiB processRAM in the finalist suite.
Its31/36 private answer is a byte-identical historical replay, not an independent
accuracy sample. Three public Python answers score6/6,6/6,4/6; TypeScript5/6,
SQL fails;52K history passes. This is supervised drafting assistance, not
unattended coding certification.

The [2GiB expert-cache alternative](profiles/qwen36-cache2048-batch512-candidate.json)
is much quicker and passes all three public Python implementations, but scores
27/36 on the private audit and fails strict TypeScript. Gemma26QAT is retained
for lower RAM use; its private audit scores19/36 despite good public Python and
one passing SQL migration. Higher weight precision did not establish a complete
workflow improvement. [Selection and exact evidence](reports/2026-10-15-campaign.md#final-profile-comparison-and-working-choice).

After downloading the pinned Qwen artifact using the setup guide, preview the
selected profile with `python lab.py run --profile qwen36-instructions-64k`.
Add `--apply` to start after reviewing available memory. Stop the existing
server before trying another profile. The lab never loads two copies together.

A later unexpected shutdown interrupted GLM Q5's private audit. Its cause is
unresolved; do not interpret the crash monitor's popup as a component diagnosis.
The earlier planned Windows Update restart is a separate event. Recovery checks
and interrupted-attempt records are in the current report.

## Repository map

```text
catalog/                 pinned model and runtime metadata
profiles/                historical reference and explicitly proposed settings
experiments/flint/       pinned Flint installer, collections and reproduction guide
scripts/                 Windows bootstrap and publication audit
desktop/                 Native resource widget, pinned installer and owned controls
docs/DESIGN.md           Desktop visual design and verified readability
benchmarks/fixtures/     synthetic project with deliberate bugs
benchmarks/questions/    frozen evaluation prompts
benchmarks/rubrics/      source-review criteria, never sent to the model
reports/                 curated measurements and their limitations
research/raw/            external research, preserved separately
research/reviews/        fact checks and decisions
docs/                    setup, methodology, plans and project log
docs/model-comparison.md current component scores and candidate dispositions
docs/model-reporting.md  standalone evidence requirements for every new model
local-data/              ignored downloads, binaries, answers and telemetry
```

Run `python -m unittest discover -s tests -v` and
`python scripts/audit_public.py` before contributing. See [CONTRIBUTING.md](CONTRIBUTING.md)
and [SECURITY.md](SECURITY.md). Original lab code/docs are MIT; external research,
model weights and llama.cpp retain their respective rights/licenses.

17October: [matched Q4/Q6 results](reports/2026-10-17-qwen-precision.json) complete; [verified candidate retirement](reports/2026-10-17-retirement.json) frees91.291GiB while retaining Q4/Gemma26 and all reports.


### Historical 9 November pre-serving checkpoint

9November recovery checkpoint: all fifteen Flint performance controls now finish normally.
The resident3/6/3GiB comparison gives cold wall123.016/117.203/113.735s,
cached-repeat5.297/3.500/5.391s and changed-input90.719/84.312/83.907s.
Extra residency helps cached repeat, but cold/changed improvement is smaller
than baseline drift; retain3GiB for matched quality follow-ups. No quality
score follows from these short32-token controls. Native private31/36 remains.
Flash Q2's11artifacts pass fresh full hashes. Direct guarded native loading
reaches READY32768 and exits normally on stdin EOF in9.390s; no questions.
Two serving attempts stop fail-closed before requests with WinError5 at
OpenProcess in the working-set guard. All descendants are cleaned up, no
new hardware event. A source lead is frontend adopt_user_defaults using file
access bits in the process token default ACL; harmless reproduction pending.
Guard now preserves traceback/error.json without changing floors or cleanup.
52offline tests and6harmless lifecycle checks pass. Four Flash growth inputs
8178/17356/33788/8178tokens match the real pinned frontend encoder offline;
no growth inference. Production remains off; no model retired or promotion.
