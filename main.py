#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes the one-line Wi-Fi password joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).
"""

import os
from pathlib import Path

JOKE = "Our Wi-Fi password is so strong even the router forgot it \u2014 now it asks me for the password."

ENTRY = "entry.txt"


def main() -> None:
    text = JOKE.strip()

    # Prefer the entry.txt sitting next to this script; fall back to the
    # embedded constant so the program still works on its own.
    sibling = Path(__file__).resolve().parent / ENTRY
    if sibling.is_file():
        candidate = sibling.read_text(encoding="utf-8").strip()
        if candidate:
            text = candidate

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / ENTRY
    out_path.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
