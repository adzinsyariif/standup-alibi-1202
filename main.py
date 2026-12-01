#!/usr/bin/env python3
"""Write the standup alibi entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "My only blocker this morning was my toddler, who hid my headset in her toy teapot at 8:59 and said it had to steep until standup ended."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
