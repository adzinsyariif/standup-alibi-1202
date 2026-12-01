#!/usr/bin/env python3
"""Write the standup alibi entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "Sorry I missed standup — my toddler hid my headset in her toy teapot and said it had to steep before the meeting."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
