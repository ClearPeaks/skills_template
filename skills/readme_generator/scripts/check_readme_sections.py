#!/usr/bin/env python3
"""Validate that a README contains the required section headings."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


REQUIRED_HEADINGS = [
    "# ",
    "## Overview",
    "## Main Workflows",
    "## Endpoints",
    "## Project Structure",
    "## Prerequisites",
    "## Local Setup",
    "## Required Secrets / Environment Variables",
    "## Development Commands",
    "## Operational Notes",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check whether a README includes all required sections."
    )
    parser.add_argument("readme", help="Path to the README file to validate.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    readme_path = Path(args.readme)

    if not readme_path.is_file():
        print(f"README not found: {readme_path}", file=sys.stderr)
        return 2

    content = readme_path.read_text(encoding="utf-8")
    missing = []

    for heading in REQUIRED_HEADINGS:
        if heading == "# ":
            if not any(line.startswith("# ") for line in content.splitlines()):
                missing.append("# Project Name")
            continue

        if heading not in content:
            missing.append(heading)

    if missing:
        print("Missing required README sections:")
        for heading in missing:
            print(f"- {heading}")
        return 1

    print(f"README sections check passed: {readme_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
