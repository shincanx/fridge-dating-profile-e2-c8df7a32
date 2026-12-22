"""Your Fridge Writes Your Dating Profile — make.fun entry.

The fridge has seen the 3 a.m. version of its owner, and it writes the
dating profile accordingly: one line, one witness, one warning.
"""

import os

ENTRY = (
    "I'm his fridge, so I've seen him at 3 a.m. in his underwear eating "
    "shredded cheese by the handful — marry him, and that scene is in "
    "your vows."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
