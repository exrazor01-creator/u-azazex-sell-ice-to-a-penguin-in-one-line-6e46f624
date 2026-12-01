"""Sell Ice to a Penguin in One Line -- entry program.

Writes a single line (at most 199 characters) pitching ice to a
penguin to /output/entry.txt. Pure stdlib, no dependencies.
"""

from pathlib import Path

ENTRY = (
    "The ice outside is free, sir, and it shows \u2014 this is single-origin "
    "glacier ice, aged ten thousand years, hand-cut, and it makes your "
    "fish taste like it summered in Monaco."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
