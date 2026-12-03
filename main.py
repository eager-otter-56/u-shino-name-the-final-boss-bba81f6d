#!/usr/bin/env python3
"""Entry for make.fun 'Name the Final Boss' (u-shino-name-the-final-boss-bba81f6d).

Writes the boss name to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text of 1 to 60 characters, not only white space; the entry
itself is one original final-boss name of one to three words, nothing else.
"""
import os

NAME = "Voidmaw"


def main() -> None:
    text = NAME
    assert 1 <= len(text) <= 60, f"gate: length {len(text)} outside 1..60"
    assert text.strip(), "gate: entry is only white space"
    assert 1 <= len(text.split()) <= 3, "brief: a boss name is one to three words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
