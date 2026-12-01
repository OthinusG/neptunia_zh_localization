#!/usr/bin/env python3
"""Validate the translation TSV and optionally export an aligned JSON corpus."""

import argparse
import csv
import hashlib
import json
import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "all_text.json"
TRANSLATIONS = ROOT / "tsv" / "translations.tsv"
EXPORT = ROOT / "all_text_cn.json"
BASELINE_SHA256 = "e81bf164fac8a6db77ca6dd17415aaa0169d29d124319cbdb3bad693e9a10541"
CONTROL = re.compile(
    r"#(?:n|[A-Za-z]+(?:\[[^\]\r\n]*\])?)"
    r"|\\n|[\r\n\t\x00]|%%|%(?:[-+#0]*\d*(?:\.\d+)?)[diuoxXfFeEgGcsp]"
)


def translation_rows():
    with TRANSLATIONS.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t", strict=True)
        if next(reader, None) != ["stable_id", "zh"]:
            raise ValueError("Expected stable_id and zh columns in the translation TSV")
        for row in reader:
            if len(row) != 2 or not all(value.strip() for value in row):
                raise ValueError(f"Invalid translation row ending at line {reader.line_num}")
            yield row


def validate():
    data = SOURCE.read_bytes()
    if hashlib.sha256(data).hexdigest() != BASELINE_SHA256:
        raise ValueError("all_text.json does not match the pinned source SHA-256")
    corpus = json.loads(data)
    entries = corpus["entries"]
    positions = {entry["stable_id"]: index for index, entry in enumerate(entries)}
    previous = -1
    count = 0
    for stable_id, text in translation_rows():
        index = positions.get(stable_id)
        if index is None:
            raise ValueError(f"Unknown stable ID: {stable_id}")
        if index <= previous:
            raise ValueError(f"Duplicate or out-of-order stable ID: {stable_id}")
        entry = entries[index]
        if not entry["jp"].strip():
            raise ValueError(f"Blank source must remain unchanged: {stable_id}")
        if CONTROL.findall(entry["jp"]) != CONTROL.findall(text):
            raise ValueError(f"Control token mismatch: {stable_id}")
        entry["zh"] = text
        previous = index
        count += 1
    return corpus, count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true", help="Write all_text_cn.json")
    args = parser.parse_args()
    try:
        corpus, count = validate()
        if args.export:
            with tempfile.TemporaryDirectory(dir=ROOT) as directory:
                staged = Path(directory) / EXPORT.name
                staged.write_text(
                    json.dumps(corpus, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                staged.replace(EXPORT)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"FAIL: {error}\n")
    print(f"PASS: {len(corpus['entries']):,} source entries, {count:,} translations")
    if args.export:
        print(f"Exported {EXPORT.name}")


if __name__ == "__main__":
    main()
