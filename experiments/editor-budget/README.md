# Check a real editor request before allocating a long context

For a policy change, [check discarded history](../../reports/2026-12-18-undo-recovery.md#use-the-checker-on-your-own-test)
before sizing the next request. [The recovery comparison](../../reports/2026-12-18-undo-context.md)
measures four real clients across the available text profiles.

## Check which tools and skills actually arrived

The [live picker trial](../../reports/2026-12-18-copilot-tool-picker.md)
used private test profiles. For the same project and model, select
**Local**, **Agent**, then **Configure Tools**. Clear the list, expand
**read** and **edit**, check only **readFile** and **editFiles**, and
confirm. Send `hi` once per fresh chat. Use the following order.

1. Read and edit.
2. All tools.
3. Read and edit again.
4. Read alone.

Record only the four Chat Completions JSON bodies in a private
directory on a controlled endpoint. Avoid authentication headers,
production credentials and personal projects. Run from the repository
root with Python 3.10 or later and the lab dependencies.

```powershell
python -m scripts.compare_copilot_picker `
  "$private/read-edit.json" "$private/all.json" `
  "$private/read-edit-again.json" "$private/read.json"
python -m scripts.verify_copilot_picker
```

The first command uses the previously captured bodies and prints only
aggregate counts and comparisons. Set `$private` to your directory first.
This check expects the same greeting, three-message text format, tool
names and separate output field as the tested provider. Examine changes
to system text, available skills and agents before comparing total
tokens. Use the second command independently to verify the public
study without private captures.

[58-model study](../../reports/2026-12-18-editor-slot-budget.md) · [Python utility](../../scripts/editor_slot_budget.py) · [CPU helper](count.cpp)

The utility reads one saved Chat Completions request on the local
computer. It reports the rendered token count and space for the
requested reply. It never contacts the endpoint. Do not commit the
request. Editor prompts can contain source code, tool descriptions
and account details.

## Recheck the published study

From the repository root, run `python -m scripts.verify_editor_slot_budget`.
This checks the 58 entries, source hashes, examples of completed slots,
published table, calibration counts and paired controls. Original private
requests stay off GitHub. Public verification cannot reconstruct them.

## Measure your own request

1. Build [count.cpp](count.cpp) against the matching llama.cpp headers,
   CPU-only shared libraries and import libraries. This study used
   [b13016](https://github.com/ggml-org/llama.cpp/tree/fac2b1567e5ad734819fb2d30287d7e64721255d)
   and the separate [Dhir CPU build](../../reports/2026-12-02-dhir-cpu-build.json).
   Use a trusted local build. Keep CUDA plugins out of the helper directory.
2. Make a private scratch directory. Save only the JSON body of one
   text request with an explicit output limit, tools and messages.
   The utility expects distinct English description fragments in the
   tool list. It declines ambiguous checks, custom sampling extensions
   it does not recognize, media and tool choices outside this study.
3. In the commands below, set the paths to your actual files. The Windows
   example assumes a Developer PowerShell, llama.cpp built as shared
   libraries with MSVC and a matching build directory. Import library
   locations can vary by generator. Run from the project root.

```powershell
$source = 'E:\lab\llama.cpp'
$build = 'E:\lab\build-cpu'
$private = 'E:\lab\private'
$env:TZ = 'UTC0'
$env:PATH = "$build\bin;$env:PATH"
cl.exe /nologo /EHsc /std:c++17 /MD /O1 /utf-8 `
    /I"$source\common" /I"$source\include" /I"$source\ggml\include" `
    experiments/editor-budget/count.cpp `
    "$build\common\llama-common.lib" "$build\src\llama.lib" `
    /Fo:"$private\count.obj" /Fe:"$private\count.exe"
if ($LASTEXITCODE) { throw 'Build failed' }
python -m scripts.editor_slot_budget --helper "$private\count.exe" `
    --scratch $private --request "$private\request.json" `
    --gguf "$private\model.gguf" --slot 131072 --input-cap 98304
```

Use the first GGUF shard when a model is split. The script reads at
most the first 32 MiB, keeps the metadata, removes split routing and
writes a temporary GGUF with zero tensors. The helper refuses files
with tensors. It creates no inference context and prints counts only.
The report used default thinking, automatic tool choice, template
parallelism unless specified by the request, and a fixed clock.
Generation-only fields such as the sampling seed and reasoning budget
do not enter this projection. The budget covers the whole reply.

With `--compare`, the utility also measures three copies. One drops
only successive identical customization updates, one keeps the
`read_file` and `replace_string_in_file` declarations, and one does
both. Every recorded call must still have its definition. These are
offline diagnostics for a particular workflow. Do not forward the
modified copies or remove tools that another task might require.
A smaller tool list selected in the editor can also change the
system message.

An exit code of 0 means the original passed the sizing checks. A
code of 1 means the original exceeded the budget. A code of 2
means the inputs or checks could not be verified. Even a successful
size check leaves allocation, speed, instruction following and
the final code to test on the intended runtime.
