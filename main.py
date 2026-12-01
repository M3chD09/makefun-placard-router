"""Placard from 3026 entry: write one deadpan museum wall card to /output/entry.txt.

The bounty gate requires 1-280 UTF-8 characters, one sentence, not
whitespace-only. The text below is checked against that gate before
anything is written, so a bad edit fails loudly instead of silently
submitting an invalid entry.
"""

from pathlib import Path

TEXT = "A 2026 Wi-Fi router: a small blinking box that carried the household internet through the air, and was restarted whenever it stopped doing so."

def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text and not text.isspace()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
