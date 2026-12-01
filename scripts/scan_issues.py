#!/usr/bin/env python3
"""Flag possible untranslated text and stiff phrasing for manual review."""

import csv
import re
import sys

from verify_alignment import translation_rows

PATTERNS = {
    "possible Japanese residue": re.compile(r"[ぁ-ゖァ-ヺｦ-ﾟ]"),
    "possible literal phrasing": re.compile(r"贵方|作为.{1,20}的存在"),
}


def main():
    scanned = warnings = 0
    try:
        for stable_id, text in translation_rows():
            scanned += 1
            for label, pattern in PATTERNS.items():
                if pattern.search(text):
                    print(f"{stable_id}: {label}")
                    warnings += 1
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(f"FAIL: {error}")
    print(f"Scanned {scanned:,} translations, {warnings:,} review warnings")


if __name__ == "__main__":
    main()
