"""Grandma's Funniest One-Liner.

A single line of at most 120 characters, in grandma's voice:
soup has been made, consent was never requested, and she is
already outside with it.
"""

import os

ENTRY = (
    "Honey, I made soup. No, you don't get a choice\u2014"
    "I'm already outside with it, and it's getting cold."
)


def main():
    assert 1 <= len(ENTRY) <= 120  # the bounty's character gate
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
