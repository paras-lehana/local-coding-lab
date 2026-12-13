# Supplemental CSV chunk diagnostics

`csv-chunks-v2` adds 32 checks to the streaming CSV evaluation. Eight
inputs each run as one chunk, as several targeted chunks, with uneven
chunks, and with empty chunks inserted inside the stream. The model-facing
prompt is the original `csv_stream` prompt from
[the frozen coding suite](../coding-v1/README.md). Keep this check data
outside the model's source attachments.

The fixture was frozen on 13 December 2026 after the archived v1 review.
It is a separately recorded post-review diagnostic for those archived
answers and a preregistered check for subsequent responses.

Review the whole answer, select the exact returned Python source, and pin
its SHA-256. Run the diagnostic inside the existing Linux grading
environment with bubblewrap:

```sh
python3 scripts/grade_csv_chunk_diagnostics.py \
  --candidate /path/to/reviewed/candidate.py \
  --candidate-sha256 REVIEWED_SHA256 \
  --output /path/to/fresh/csv-chunks-v2.json
```

The launcher verifies the fixture and original Python evaluator hashes,
then confirms the isolated namespaces and read-only files. It writes a
verdict only after all 32 checks return in order. Keep the candidate
source and raw isolated receipt in the campaign data directory.
[Grading and evidence rules](../../../docs/grading.md)
