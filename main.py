#!/usr/bin/env python3
"""One-line session expiry notice for make.fun competition u-azazex-your-session-has-expired-the-one-line-6bbcc24e"""

import os
import sys
from pathlib import Path


def main() -> int:
    # The chosen one-liner
    line = "Your session left for a user who types faster — kept the draft as severance"

    # Resolve output directory from MAKEFUN_OUTPUT_DIR env var, default /output
    # Paths resolved from program's own location (this script's directory)
    script_dir = Path(__file__).parent.resolve()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).resolve()

    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write entry.txt
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line, encoding="utf-8")

    # Echo to stdout
    print(line)

    return 0


if __name__ == "__main__":
    sys.exit(main())