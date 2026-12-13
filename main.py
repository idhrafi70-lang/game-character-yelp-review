"""A game character's one-line Yelp review of its player, written to /output/entry.txt.

Entry for the make.fun bounty "Your Game Character's One-Line Yelp Review
of How You Play" (u-azazex-your-game-character-s-one-line-yelp-review-d1c01153).

The program writes one text to /output/entry.txt: a single line,
156 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

REVIEW = "★☆☆☆☆ Quest-giver here. He skipped my 3-minute cutscene, spent 40 minutes lost, then asked where the door was. Behind me. I'd been pointing the entire time."


def main() -> None:
    # Gate check: the entry must be one line, 1-199 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} chars, gate is 1-199")
    if "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be a single non-empty line")
    # Brief check: star rating, the one concrete player habit and both
    # numbered beats (3-minute skip, 40 minutes lost) must stay in.
    for marker in ("★☆☆☆☆", "cutscene", "3-minute", "40 minutes"):
        if marker not in REVIEW:
            raise ValueError(f"review is missing its {marker!r} beat")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != REVIEW:
            raise ValueError("written entry does not match the review")


if __name__ == "__main__":
    main()
