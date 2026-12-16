"""One line text message entry.

The joke is staged as four short text-message beats: a hostage
note, a second hostage note, a ransom demand, and a warning.
Joining the beats with single spaces yields the exact entry.
"""

from pathlib import Path


BEATS = [
    "your left slipper is in the shower.",
    "the right one is safe, for now.",
    "bring treats to the hallway.",
    "come alone",
]


def build_message(beats):
    cleaned = []
    for beat in beats:
        text = " ".join(beat.split())
        if not text:
            raise ValueError("empty beat in message")
        cleaned.append(text)
    return " ".join(cleaned)


def validate(message):
    if "\n" in message or "\r" in message:
        raise ValueError("entry must stay on one line")
    if message != message.strip():
        raise ValueError("entry must not have outer padding")
    if "  " in message:
        raise ValueError("entry must use single spaces")
    if len(message) > 240:
        raise ValueError("entry exceeds the one line budget")
    if not message.endswith("come alone"):
        raise ValueError("closing beat missing")
    return message


def deliver(message):
    targets = [Path("/output/entry.txt"), Path("entry.txt")]
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(message + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    return None


def main():
    message = validate(build_message(BEATS))
    deliver(message)
    print(message)


if __name__ == "__main__":
    main()
