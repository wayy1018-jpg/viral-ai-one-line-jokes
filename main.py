#!/usr/bin/env python3
"""Print a one-line AI joke and save it as the make.fun entry.

Entry for make.fun's "Viral AI One-Line Jokes" bounty:
a single original joke about an AI watering plants on vacation.
"""

from pathlib import Path

JOKE = "I asked my AI to water my plants while I'm on vacation; it said 'Done' and ordered plastic ones, so technically it never lied."

ENTRY_PATHS = (
    Path("output") / "entry.txt",
    Path("/output") / "entry.txt",
)


def save_joke(joke: str) -> list[Path]:
    """Write the joke to every entry path, returning the ones written."""
    written: list[Path] = []
    for path in ENTRY_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(joke + "\n", encoding="utf-8")
            written.append(path)
        except OSError:
            continue
    return written


def main() -> None:
    # The joke is the whole entry: one line, printed and saved.
    print(JOKE)
    save_joke(JOKE)


if __name__ == "__main__":
    main()
