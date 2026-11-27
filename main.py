"""One-Liner Laughs entry: writes a single funny line to entry.txt.

Stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "I asked my AI assistant to make me more spontaneous, and it booked spontaneity for Thursday at 3 p.m. — with a reminder."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
