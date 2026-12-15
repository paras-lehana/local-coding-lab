"""Compare MSVC link /dump listings for a matched GGML DLL experiment."""

import argparse
import json
from pathlib import Path
import re


EXPORT_ROW = re.compile(r"[ \t]*(\d+)[ \t]+[0-9A-Fa-f]+[ \t]+[0-9A-Fa-f]{8}[ \t]+(\S+)[ \t]*")
IMPORT_ROW = re.compile(r"[ \t]*[0-9A-Fa-f]+[ \t]+(\S+)[ \t]*")
IMPORT_METADATA = (
    "Import Address Table", "Import Name Table", "time date stamp", "Index of first forwarder reference",
)


def export_names(dump: str) -> dict[str, int]:
    """Read a complete table containing only direct, named exports."""
    count = re.search(r"^\s*(\d+) number of names\s*$", dump, re.MULTILINE)
    funcs = re.search(r"^\s*(\d+) number of functions\s*$", dump, re.MULTILINE)
    table = re.search(r"^[ \t]*ordinal hint RVA[ \t]+name[ \t]*$", dump, re.MULTILINE)
    if not count or not funcs or not table or count[1] != funcs[1] or int(count[1]) < 1:
        raise ValueError("Expected a complete listing of named DLL exports")

    result = {}
    for line in dump[table.end():].splitlines():
        if line.strip() == "Summary":
            break
        if not line.strip():
            continue
        row = EXPORT_ROW.fullmatch(line)
        if not row or row[2] in result:
            raise ValueError("Unexpected, duplicate or forwarded export row")
        result[row[2]] = int(row[1])
    if len(result) != int(count[1]) or len(set(result.values())) != len(result):
        raise ValueError("Missing or repeated export rows")
    return result


def imports_from(dump: str, module: str) -> set[str]:
    """Read named imports for one DLL from link /dump /imports:<DLL>."""
    required = set()
    in_module = False
    for line in dump.splitlines():
        stripped = line.strip()
        if stripped.lower() == module.lower():
            in_module = True
        elif stripped == "Summary" or stripped.lower().startswith("section contains "):
            in_module = False
        elif in_module and stripped and not stripped.endswith(IMPORT_METADATA):
            row = IMPORT_ROW.fullmatch(line)
            if not row or row[1].lower() == "ordinal":
                raise ValueError(f"Expected a named import from {module}")
            required.add(row[1])
    if not required:
        raise ValueError(f"No named imports found from {module}")
    return required


def compare_exports(exports: dict[str, int], importers: dict[str, set[str]],
                    reference: dict[str, int] | None) -> dict:
    """Report required symbols missing from a candidate and matched-build drift."""
    missing = {name: sorted(symbols - exports.keys()) for name, symbols in importers.items()}
    result = {
        "named_exports": len(exports),
        "imported_names_by_file": {name: len(symbols) for name, symbols in importers.items()},
        "distinct_required_names": len(set().union(*importers.values())),
        "missing_imports_by_file": missing,
        "all_required_names_present": not any(missing.values()),
    }
    if reference is not None:
        result["reference_export_comparison"] = {
            "named_exports": len(reference),
            "missing_names": sorted(reference.keys() - exports.keys()),
            "added_names": sorted(exports.keys() - reference.keys()),
            "changed_ordinals": sorted(name for name in reference.keys() & exports.keys() if exports[name] != reference[name]),
            "same_names_and_ordinals": exports == reference,
        }
    return result


def read_dump(path: Path) -> str:
    """Read a linker dump created with /nologo, including Windows paths."""
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exports", type=Path, required=True)
    parser.add_argument("--reference-exports", type=Path)
    parser.add_argument("--module", default="ggml-base.dll")
    parser.add_argument("--imports", nargs=2, action="append", metavar=("IMPORTER", "DUMP"), required=True)
    args = parser.parse_args()
    try:
        imports = {name: imports_from(read_dump(Path(path)), args.module) for name, path in args.imports}
        if len(imports) != len(args.imports):
            raise ValueError("Importer names must be unique")
        reference = export_names(read_dump(args.reference_exports)) if args.reference_exports else None
        result = compare_exports(export_names(read_dump(args.exports)), imports, reference)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    print(json.dumps(result, indent=2))
    matched = result.get("reference_export_comparison", {}).get("same_names_and_ordinals", True)
    return 0 if result["all_required_names_present"] and matched else 1


if __name__ == "__main__":
    raise SystemExit(main())
