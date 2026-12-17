"""Libre-inspired kitchen perfume entry writer.

The recipe is a 100 g eau de parfum at 18% fragrance oils, weighed in
whole grams so a beginner with a 1 g kitchen scale can measure every
ingredient: 7 g top, 5 g heart and 6 g base oils plus 82 g perfumer's
alcohol. The finished text is kept as one immutable constant and
written verbatim, so the published formula never drifts between runs.
Lavender bridges the top and heart; the ambergris is an accord, named
as one, keeping the blend an original inspired-by interpretation.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "Libre, Kitchen-Weighed \u2014 original, inspired by Libre's public "
    "notes, not its formula. 100g eau de parfum, 18% oils, whole grams "
    "only (1g scale):\n"
    "Top: lavender 3g, mandarin 2g, blackcurrant 1g, petitgrain 1g (7g).\n"
    "Heart: orange blossom 3g, jasmine 2g; lavender carries through (5g).\n"
    "Base: musk 2g, vanilla 2g, cedar 1g, ambergris accord 1g (6g).\n"
    "Perfumer's alcohol 82g. Check: 7+5+6=18g oils; 18+82=100g.\n"
    "1. Bottle on scale; tare. Add base, heart, then top oils, taring "
    "after each. Cap, swirl 30 sec.\n"
    "2. Add alcohol by funnel; cap, shake 1 min.\n"
    "3. Macerate dark/cool 21 days, shaking daily week one, until citrus "
    "settles over vanilla-musk.\n"
    "4. Chill 48h; coffee-filter into spray bottle if cloudy.\n"
    "Safety: patch-test one spray on inner elbow, wait 24h; skip if "
    "itchy/red, keep off broken skin/eyes."
)


def main():
    """Write ENTRY verbatim to OUTPUT_PATH, creating the directory."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
