"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence excuse for being late to the gate file
(/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

EXCUSE = (
    "I waved at a neighbor I don't know and had to invent a whole "
    "friendship before I could leave the hallway."
)


def excuse() -> str:
    """Return the excuse, guaranteed to fit the 1-160 character gate."""
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 160, f"excuse is {len(line)} characters"
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse())


if __name__ == "__main__":
    main()
