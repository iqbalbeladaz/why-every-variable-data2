#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

Why Every Variable Is Now data2: The One-Liner
Deterministic: always writes the same validated line.
"""
import os
from pathlib import Path

ENTRY = 'I renamed every variable to data2 because data was already taken, and leaving the rest descriptive would have singled data2 out as the only mistake.'


def main() -> None:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line, exactly as judged")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # One trailing newline: the judged text stays the single line above.
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
