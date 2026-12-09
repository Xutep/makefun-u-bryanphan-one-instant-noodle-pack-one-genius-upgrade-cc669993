#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence describing the one best
real-world upgrade for a packet of instant noodles to /output/entry.txt.
Deterministic, standard library only.
"""

import os

# The entry: one sentence, one upgrade (a swirled egg), 138 characters.
SENTENCE = (
    "Crack an egg into the bubbling broth and swirl it into silky golden "
    "ribbons that turn the cheap packet into a rich, restaurant-grade bowl."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
