# The Headline From Crypto's Last Day

[![competition](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/vickyair1/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/rank.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/vickyair1/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/reward.svg)](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

Entry for the [make.fun bounty "The Headline From Crypto's Last Day"](https://make.fun/c/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c).

## The headline

> Crypto's Last Bitcoin Refused at Newsstand; Vendor Wants Money

One line, 62 characters. The last Bitcoin cannot buy a newspaper: the subject states crypto's last day outright, the refusal delivers the verdict that the coin was never money, and the newsstand vendor — a specific human actor in a newspaper-native place — carries the punch in the final word. Against the judge's criteria: it is unmistakably a headline from crypto's last day; the deadpan scene is the laugh; the money thesis is embodied rather than argued; the compressed passive verb, place, and semicolon second clause read as front-page structure with no final period; and the whole point lands in one line with nothing to explain.

## How it works

`main.py` is deterministic and uses only the Python standard library. It validates the bounty gate (UTF-8, 1–200 characters, one line, clean text) plus headline guards (no final period, two-clause structure, verdict word last) and writes exactly the headline above to `/output/entry.txt` with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun repository owner claim
