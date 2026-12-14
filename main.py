#!/usr/bin/env python3
"""Emit the one-line late excuse stored in entry.txt."""

import os
from pathlib import Path


def main() -> None:
    entry = (Path(__file__).resolve().parent / "entry.txt").read_text(
        encoding="utf-8"
    ).strip()
    if not entry or "\n" in entry:
        raise SystemExit("entry.txt must contain exactly one non-empty line")
    # The brief states no character ceiling; 200 is a self-imposed guard
    # so a future edit cannot silently bloat the one-liner. Fail loudly.
    if len(entry) > 200:
        raise SystemExit(
            f"entry.txt is {len(entry)} characters; the limit is 200"
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes((entry + "\n").encode("utf-8"))
    os.chmod(output_path, 0o644)
    print(entry)


if __name__ == "__main__":
    main()
