"""Cat's Out-of-Office: write the cat's auto-reply to entry.txt.

Revised after duelling five candidates against the judge brief: the
meetings/naps/food-bowl version read like a stock cat joke, so it was
replaced with the door line -- promotion to in-charge plus the very
specific feline need for a door to be open without using it.
"""

import os

LINE = (
    "Out of office: my human is on vacation and left me in charge. "
    "For urgent matters, please open the door. "
    "I won't go through it, but I needed it open."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
