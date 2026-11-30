"""The Funniest Gym Excuse — one line, the funniest excuse for skipping the gym today.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
with no trailing newline, and prints it to stdout.
"""

import os

EXCUSE = "I skipped the gym today because my watch congratulated me on 12 steps, and I didn't want to ruin its confidence."
# One line, 112 characters: inside the gate of 1 to 200 characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print(EXCUSE, end="")


if __name__ == "__main__":
    main()
