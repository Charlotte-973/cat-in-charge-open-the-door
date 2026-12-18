"""Emit the feline auto-reply for the vacationing human's inbox."""

import os
from pathlib import Path

FRAGMENTS = [
    "Out of office: my human is on vacation ",
    "and left me in charge. ",
    "For urgent matters, please open the door. ",
    "I won't go through it, ",
    "but I needed it open.",
]


def build_reply():
    reply = "".join(FRAGMENTS)
    assert 1 <= len(reply) <= 200
    return reply


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(build_reply(), encoding="utf-8")


if __name__ == "__main__":
    main()
