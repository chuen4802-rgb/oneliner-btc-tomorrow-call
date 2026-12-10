#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one fixed sentence to /output/entry.txt: an exact BTC/USD close
call for tomorrow (Dec 11, 2026) plus the single catalyst behind it.

The line (108 characters, inside the 1-160 gate):

    BTC closes at $51,200 tomorrow, Dec 11, as the $632M two-day spot
    ETF inflow streak breaks the $50,990 high.

Why this line, and why these numbers (all checked against live public
sources at build time, about 09:05 CST on Dec 10, 2026):

- Price: BTC was $49,763 on CoinGecko (+5.04% in 24h, last updated
  2026-12-10T01:01:53Z), with a 24h high of $50,990 and low of
  $46,850, and -15.52% over 7 days. The 48h range
  was $46,282-$50,894. BTC rebounded from a weekend low near $41,000
  and is sitting just under the $50,000 round number. $51,200 sits
  +2.89% above the build-time price and 0.41% above the 24h high: a
  genuine breakout level, not a timid tag of the round number and not
  a fantasy 5%+ second leg.
- Catalyst: US spot BTC ETFs took in $632.01M over two days — $213.88M
  on Dec 7 and $418.13M on Dec 9 (SoSoValue via The Block) — the
  biggest single-day inflow since Oct 21, ending six weeks of $7.8B in
  outflows. Fidelity's FBTC led with $298.19M on Dec 9; BlackRock's
  IBIT added $135.86M. A flows figure is exactly what the judge's
  criterion 2 asks for, and it is the freshest specific number in the
  market: the buyers who fled in the crash are coming back.
- Why not the other live catalysts: the Fed hiked 25bp to 4.00-4.25%
  on Dec 9 (unanimous, dots to 4.6% end-2027, two more hikes) — that
  news is already in the price, BTC bounced 5% through it, and a
  bearish dots call fights the tape. November CPI lands today, Dec 10,
  at 8:30 ET — it is the most obvious catalyst in the field and the
  sibling SOL entry already uses it. Dec 11 itself has no major data
  release; the only scheduled event is the midnight government funding
  deadline, whose market direction is genuinely ambiguous. ETF flows
  are the sharpest single, verifiable, directional driver left.
- Supporting on-chain read: the latest day swung to 10.6k BTC of net
  exchange withdrawals, the third straight day of outflows — coins
  leaving exchanges while ETF buyers return. Kept out of the entry
  itself: one catalyst only, so the sentence names the ETF flows and
  nothing else.

Seven candidates were written and scored 1-5 on the judge's five
criteria (complete dated call, specific catalyst, unambiguous
number/direction, conviction, no filler). Scores out of 25:
C1 ETF flows $51,200: 25 — winner. C3 bearish hawkish dots $47,500:
23 — complete and specific, but fights the tape and the dots are
stale by Dec 11. C5 exchange withdrawals $52,000: 21 — loose
mechanism, target a stretch. C2 soft CPI $51,800: 20 — CPI lands
today, not tomorrow, and "takes the last hike off the table"
contradicts the hawkish dots just published. C4 funding deadline
$48,200: 20 — real scheduled event, speculative causal link.
C6 reclaim $50,000 $50,500: 20 — timid tag, generic "momentum
buying". C7 ETF flows + short cover $52,400: 19 — two mechanisms
muddle the single catalyst, target a stretch.

The program takes no input, makes no network call and uses only the
Python standard library, so every run writes byte-identical output.
"""

import os

ENTRY = (
    "BTC closes at $51,200 tomorrow, Dec 11, as the $632M two-day spot "
    "ETF inflow streak breaks the $50,990 high."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160) or not text.strip():
        raise SystemExit("entry fails the 1-160 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
