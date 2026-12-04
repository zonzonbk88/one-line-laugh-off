"""The One-Line Laugh-Off — entry writer.

Writes a single funny line to entry.txt. Standard library only.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
otherwise /output. No trailing newline in the entry text.

Chosen device: Device 3 — reversal in the final words (from the
candidates log). The winning line was candidate 5, polished variant 5c:
it won the pairwise tournament 4-0 among five candidates and beat the
runner-up (candidate 2, the headphones self-own) in the final duel.
Why it wins: the punchline is a concrete verbatim artifact — a
spreadsheet literally titled 'Things I Was Supposed to Do in 2019.'
— so the twist lands in the last word group, is fresh and specific
(a 7-year-old to-do list), and needs no second beat. The opening
("My whole life is now one spreadsheet") sets up an ordinary
organization claim, and the title reverses it into a confession of
seven years of procrastination. Variant 5c is the tightest of the
three polish variants (83 chars vs 105/103): "now" carries the
organizing beat and nothing trimmable is left.
"""

import os


ENTRY = (
    "My whole life is now one spreadsheet, titled "
    "'Things I Was Supposed to Do in 2019.'"
)


def verify_entry(entry: str) -> str:
    """Validate the entry against the bounty gate and return it unchanged.

    Gate: UTF-8 text, 1-200 chars, a single line, not only whitespace,
    with no leading/trailing whitespace and no trailing newline.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not entry:
        raise ValueError("entry is empty (gate requires 1-200 chars)")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} chars (gate allows at most 200)")
    entry.encode("utf-8")
    return entry


def main() -> None:
    text = verify_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
