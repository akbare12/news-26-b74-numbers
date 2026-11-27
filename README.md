# The World in One Page — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b74-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b74-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026:
50 stories across 10 regions in a single 1024×1024 front page.

## Layout (V72)

Masthead, then an honest DATE CHECK, then a split page: on the left a
tall Macy's hero (balloon art on top, text below) with the Hormuz and
tariff heroes as horizontal bands underneath; on the right a tall world
map with 12 numbered pins, a pin index, and a 2×5 card grid. Pins whose
true positions would overlap (London/Cologne/Oslo/Kyiv/Moscow and
Khasab/Dubai) are drawn with display offsets and leader lines to their
true spots; every pair of displayed pin centres is at least 18 px apart
(asserted in `gen.py`). Below,
a full-width ALSO section with 37 more stories, a timeline strip, and
a footer with the [C] / [R] / [CL] legend and sources.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — first weather
   postponement ever; the NYC storm grounds the giant balloons and
   the parade moves to Sat 28 Nov, 08:30 ET.
2. **Hormuz: IRGC claims 2 tankers hit mines** — a supertanker
   carrying 2M barrels off Khasab, Oman; the claim is unverified.
3. **Trump tariffs: markets rebound** — STOXX +1.6% as the new
   levies look softer than feared; China faces 20%, the EU 15%.

## Fact tags

Every story carries a literal tag: `[C]` confirmed, `[R]` reported,
`[CL]` claim / 25 Nov event. Items that happened on 25 Nov are
marked `[CL] 25 Nov` and the DATE CHECK says so plainly — nothing
here pretends a 25 Nov event happened on 26 Nov. The only `[R]`
items are the UK drone alert and the Nvidia AI-server halt; the
Moscow budget vote and the Netanyahu ruling are `[C]`, and Starmind
is `[CL]` dated 25 Nov.

## Files

- `gen.py` — renders `entry.png` at build time (Pillow).
- `main.py` — stdlib-only; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.
- `entry.png` — the 1024×1024 front page (≤ 1 MiB).

## Build

```sh
python3 gen.py        # renders entry.png
python3 main.py       # copies it to $MAKEFUN_OUTPUT_DIR (or ./out)
```

## Verification

- `entry.png`: 1024×1024, 179027 bytes,
  sha256 `cb1298843b72197445d55945213fa93a860f1d6cbc474afc62da7e829af2e3f7`
- Rendered twice with `python3 gen.py`: both runs produce the identical
  sha256 (deterministic). The pin-spacing assert in `gen.py` passes:
  every pair of displayed pin centres is at least 18 px apart
  (minimum 23.0 px).
- `main.py` is stdlib-only and verified in a stdlib-only venv (no
  Pillow): run from a different cwd, repo copied read-only, empty
  output dir — it copies `entry.png` and the output sha256 matches.
- 50 stories: 3 heroes + 10 cards + 37 ALSO items.

Sources: Reuters, AP, BBC, CNN, NPR, UKMTO, ONS, KCNA.
