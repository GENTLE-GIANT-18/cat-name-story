"""Take the cat's story from entry.txt and put it in /output/entry.txt.

The story is one line in entry.txt. This script copies it exactly
to the output path, changing nothing along the way.
"""

from pathlib import Path


def read_story():
    base = Path(__file__).resolve().parent
    return (base / "entry.txt").read_text(encoding="utf-8")


def deliver_story():
    text = read_story()
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"story delivered: {len(text)} characters")


if __name__ == "__main__":
    deliver_story()
