"""Explain Your Job to Grandma in One Line — editor pass.

One sentence, 161 characters, 25 words (gate: 1-200 chars, max 25).
Editor changes: the job is now explained by what it stops — thieves
stealing — instead of the vague verb "guard", so grandma knows what
a cybersecurity analyst actually does by the end of the line. Her
handbag is clutched (her real market posture), and the slap lands
last on "sneaky wandering hands", using the full 25-word allowance.
"""

import os

ENTRY = (
    "Grandma, I'm a cybersecurity analyst: I stop thieves stealing "
    "from company computers, like you clutch your handbag at the "
    "market and slap sneaky wandering hands."
)

assert len(ENTRY) == 161, len(ENTRY)
assert len(ENTRY.split()) == 25, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 200
assert ENTRY.count(".") == 1  # one sentence


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
