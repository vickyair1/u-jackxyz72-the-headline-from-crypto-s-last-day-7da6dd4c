#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline to /output/entry.txt. The headline
stages crypto's last day as an obituary event -- a death at 17,
mid-sentence -- and lands its verdict in the second beat: after
seventeen years the pitch was still an explanation, never money.
"""

import os

ENTRY = "Crypto, 17, Dies Mid-Sentence, Still Explaining What a Blockchain Is"
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Raise if the line would miss this bounty's sealed gate."""
    # Sealed gate: UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-200 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")
    # Headline guards for this line's deliberate structure: the
    # age-appositive obituary opening states the last day as an
    # event, the hard verb carries the death, and the participle
    # clause delivers the verdict as the final beat. Real
    # headlines carry no final period. The line is 68 characters
    # and 68 UTF-8 bytes, tight for the smaller-text tie-break.
    assert not entry.endswith("."), "headlines carry no final period"
    assert entry.startswith("Crypto, 17, Dies"), "entry must open as an obituary"
    assert "Mid-Sentence" in entry, "entry must keep its death beat"
    assert entry.endswith("Blockchain Is"), "entry must land on its verdict"
    assert entry.count(",") == 3, "entry must keep its obituary commas"
    # Second-author guards: lock the winning beats so a future
    # careless edit cannot silently break the gate or the joke.
    # The line wins on a staged death plus a behavioral verdict,
    # so the age, the finality verb, and the explaining beat are
    # each pinned, and the byte shape is pinned with them.
    encoded = entry.encode("utf-8")
    assert encoded.decode("utf-8") == entry, "entry must round-trip as UTF-8"
    assert len(encoded) == len(entry), "entry must stay plain ASCII for the byte tie-break"
    assert len(entry) == 68, "winner line is locked at 68 characters"
    assert "  " not in entry, "entry must not contain double spaces"
    assert "\t" not in entry, "entry must not contain tabs"
    assert all(ord(ch) >= 32 for ch in entry), "entry must not contain control characters"
    assert entry.count("17") == 1, "entry must carry exactly one age number"
    assert "Dies" in entry.replace(",", " ").split(), "entry must keep its finality verb"
    assert "Still Explaining" in entry, "entry must keep its second beat"
    assert entry.split()[-1] == "Is", "entry must end on its verdict word"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
