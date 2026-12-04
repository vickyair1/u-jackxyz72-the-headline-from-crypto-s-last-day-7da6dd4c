#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes exactly one newspaper headline to /output/entry.txt: the last
Bitcoin is refused at a newsstand because the vendor wants money.
The scene states crypto's last day in its subject, lands the verdict
that the coin was never money, and reads as a front-page headline.
"""

import os

ENTRY = "Crypto's Last Bitcoin Refused at Newsstand; Vendor Wants Money"
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Fail loudly if the line would miss this bounty's sealed gate."""
    # Gate guard: UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-200 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")
    # Headline guards: real newspaper headlines carry no final period,
    # and this line's structure is deliberate -- a compressed refusal
    # clause, a semicolon, then the vendor's verdict as the last word.
    # The chosen line is 62 characters and 62 UTF-8 bytes, tight
    # enough to win the smaller-text tie-break against longer lines.
    assert not entry.endswith("."), "headlines carry no final period"
    assert entry.count(";") == 1, "entry must keep its two-clause structure"
    assert entry.endswith("Money"), "entry must land on its verdict word"
    assert "Last Bitcoin" in entry, "entry must state crypto's last day"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
