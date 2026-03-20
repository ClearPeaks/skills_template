#!/usr/bin/env python3
"""Validate that an orchestrated documentation bundle contains both files."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check whether the generated documentation bundle contains both files."
    )
    parser.add_argument("readme", help="Path to the generated README file.")
    parser.add_argument(
        "contributing", help="Path to the generated CONTRIBUTING file."
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    expected_files = [
        ("README", Path(args.readme)),
        ("CONTRIBUTING", Path(args.contributing)),
    ]

    missing = [label for label, path in expected_files if not path.is_file()]

    if missing:
        print("Missing generated documentation files:", file=sys.stderr)
        for label in missing:
            print(f"- {label}", file=sys.stderr)
        return 1

    print(
        "Documentation bundle check passed: "
        f"{expected_files[0][1]} and {expected_files[1][1]}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
