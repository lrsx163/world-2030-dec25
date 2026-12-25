#!/usr/bin/env python3
"""The Sick Note Triangle — one-line world prediction for 2030.

Writes the entry line to /output/entry.txt (gate: 1-180 characters).
"""

import os

ENTRY = (
    "In 2030, your kid's sick note will be drafted by her AI, "
    "approved by yours, and flagged as suspicious by the teacher's."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
