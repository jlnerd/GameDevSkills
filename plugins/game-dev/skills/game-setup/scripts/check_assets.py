#!/usr/bin/env python3
"""Check that every asset file is covered by a licence row in game/assets.csv."""
import argparse
import csv
import sys
from pathlib import Path

FIELDS = ["path", "source", "license", "author", "url", "notes"]
SOURCES = {"claude", "pack", "owner"}
SKIP_SUFFIXES = {".import", ".meta", ".uid", ".md"}


def check(root, folders, ledger="game/assets.csv"):
    root = Path(root).resolve()
    ledger_path = root / ledger
    if not ledger_path.is_file():
        return [f"{ledger}: missing"]
    with ledger_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            return [f"{ledger}: header must be {','.join(FIELDS)}"]
        rows = list(reader)

    errors = []
    exact, prefixes = set(), []
    for number, row in enumerate(rows, start=2):
        path = (row["path"] or "").strip()
        where = f"{ledger}:{number}"
        if not path:
            errors.append(f"{where}: empty path")
            continue
        if row["source"] not in SOURCES:
            errors.append(f"{where}: source must be one of {sorted(SOURCES)}")
        if not (row["license"] or "").strip():
            errors.append(f"{where}: no license")
        if row["source"] == "pack" and not (row["url"] and row["author"]):
            errors.append(f"{where}: pack assets need a url and an author")
        if not (root / path).exists():
            errors.append(f"{where}: {path} does not exist")
        if path.endswith("/"):
            prefixes.append(path)
        else:
            exact.add(path)

    for folder in folders:
        base = root / folder
        if not base.is_dir():
            errors.append(f"{folder}: not a folder")
            continue
        for file in sorted(base.rglob("*")):
            if not file.is_file() or file.name.startswith(".") or file.suffix in SKIP_SUFFIXES:
                continue
            relative = file.relative_to(root).as_posix()
            if relative not in exact and not any(relative.startswith(p) for p in prefixes):
                errors.append(f"{relative}: no row in {ledger}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="+", help="asset folders, relative to --root")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    errors = check(args.root, args.folders)
    for error in errors:
        print(error)
    print(f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
