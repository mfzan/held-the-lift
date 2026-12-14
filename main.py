"""Write one excuse for being late to /output/entry.txt.

The line is built like a text you'd actually send a boss: it opens with
the plain fact (ten minutes late), gives one concrete, blameless cause
(a small courtesy in the lift), then flips in the last few words — the
kindness gets paid forward to an absurd crowd. No villain, no
explaining the joke; the reversal is the punchline.
"""

import os

# Tightened after a second read: "10 mins" and "on 4" are how someone
# actually texts this, and the shorter run-up lands the flip faster.
LINE = (
    "Sorry, 10 mins late — I held the lift for Mrs. Patel on 4, "
    "and she held it for everyone she's ever met."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
