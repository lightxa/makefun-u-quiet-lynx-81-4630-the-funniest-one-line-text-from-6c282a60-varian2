"""Write one 3 A.M. cat text to /output/entry.txt.

The joke runs as a deadpan hostage note in text-message register:
one concrete household casualty (the left slipper, relocated to
the shower), a quiet threat hanging over its pair, and the demand
saved for the final clause, where "come alone" reframes a cat
dragging footwear around the house as a ransom negotiation.
"""

from pathlib import Path

ENTRY = (
    "your left slipper is in the shower. the right one is safe, "
    "for now. bring treats to the hallway. come alone"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the one-line gate."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
