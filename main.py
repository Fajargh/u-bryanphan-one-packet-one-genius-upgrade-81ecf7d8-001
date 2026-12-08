#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
The upgrade is black-garlic tare stirred into the broth, finished with
charred-scallion oil -- no egg, no cheese, no chili oil.
"""

import os

SENTENCE = (
    "Stir black-garlic tare into the broth, then drizzle charred-scallion oil "
    "over the top, so the noodles arrive glossy, smoky and umami-deep, "
    "steaming with a slow savoury heat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars, must be 1-180"
    # No trailing newline: the gate measures the file's exact character count.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
