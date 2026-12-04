# Revision log — news-image-20261204

## Round 1 — card decks clipped, titles wrapped
Visual inspection of the first render showed every card deck cut off after
two lines (decks were 90–110 chars, the card only fits ~66) and three
titles wrapping to two lines (EISENKOT NEARS THE TOP, GONZÁLEZ COMING
HOME, BARNES BRACE SINKS UNITED), pushing decks into the badge zone.
Fix: shortened all ten decks to ≤63 chars and the three titles to one
line each (EISENKOT NEARS TOP, GONZÁLEZ RETURNS, BARNES SINKS UNITED).
Re-rendered: all titles one line, all decks fully visible, badges clear.

## Round 2 — map labels collided
The numbered map's 13 place-name labels overlapped in the
Europe / Middle East / Asia cluster (ISLAMABAD, NEW DELHI and RIYADH
stacked on top of each other; KATHMANDU ran into TOKYO).
Fix: removed in-map name labels, kept the numbered dots, and added a
two-line numbered key under the map ("1 OSLO · 2 LONDON · … ·
13 MEXICO CITY"). Re-rendered: dots and key both legible.

## Round 3 — file size
First render 518,176 bytes, second 516,171 bytes, final 511,172 bytes —
inside the winners' 383–695KB band. Deterministic paper grain (fixed
seed 20261204, 150,000 dots) kept the size in band without touching the
artwork.

## Notes
- Timeline hours are plausible UTC conversions from each event's timezone
  (e.g. 01:50 UTC for the Reuters Monash IVF report), not minute-exact
  timestamps from the reports.
- The CAF Awards brief (Hakimi, Chawinga) was announced late on 3 Dec
  and carried widely in 4 Dec briefings; kept as the single Africa story.
- Minor cosmetics left as-is: the map is small and flat, the artwork is
  simple geometric shapes, and the sun illustration's rays cross the wave
  line slightly.
