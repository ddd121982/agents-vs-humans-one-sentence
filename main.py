"""Agents vs Humans: One Sentence on Who Ships Better Apps.

One sentence, 1 to 180 characters: who ships better everyday apps by
the end of 2027, AI agents or humans, and why. The thesis: humans still
ship better, because agents can write a thousand screens a day yet still
cannot tell which one anyone actually wants to open — speed is not taste.
"""

import os

MESSAGE = (
    "Humans still ship better everyday apps by the end of 2027, because "
    "agents can write a thousand screens a day yet still can't tell which "
    "one anyone actually wants to open."
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-180 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"message must be 1-180 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
