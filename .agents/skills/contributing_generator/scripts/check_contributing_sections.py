#!/usr/bin/env python3
"""Validate that a CONTRIBUTING guide contains the required section headings."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


REQUIRED_HEADINGS = [
    "# ",
    "## Getting Started",
    "## Development Workflow",
    "## Quality Checks",
    "## Pull Requests",
    "## Notes For Contributors",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check whether a CONTRIBUTING guide includes all required sections."
    )
    parser.add_argument("contributing", help="Path to the CONTRIBUTING file to validate.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    contributing_path = Path(args.contributing)

    if not contributing_path.is_file():
        print(f"CONTRIBUTING file not found: {contributing_path}", file=sys.stderr)
        return 2

    content = contributing_path.read_text(encoding="utf-8")
    missing = []

    for heading in REQUIRED_HEADINGS:
        if heading == "# ":
            if not any(line.startswith("# ") for line in content.splitlines()):
                missing.append("# Contributing")
            continue

        if heading not in content:
            missing.append(heading)

    if missing:
        print("Missing required CONTRIBUTING sections:")
        for heading in missing:
            print(f"- {heading}")
        return 1

    print(f"CONTRIBUTING sections check passed: {contributing_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
