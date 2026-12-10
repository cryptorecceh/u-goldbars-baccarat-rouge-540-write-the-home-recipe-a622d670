#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe -- Baccarat Rouge 540, inspired-by.

A program that writes one short DIY recipe recreating the Baccarat
Rouge 540 scent at home from its public notes to /output/entry.txt.

Pure Python standard library only (os, sys). No network, no randomness,
no clock, no input: the same run always writes the same bytes.

The recipe is an original inspired-by blend built from the public
notes (saffron and jasmine on top; amberwood and ambergris in the
heart; fir balsam, cedar, sugar cane, ambroxan and oakmoss in the
base), not a copy of the commercial formula. Ambroxan is the spine:
it stands in for both the ambergris heart and the amberwood base.
"""

import os
import sys

RECIPE = """Baccarat Rouge 540 at home \u2014 inspired-by EDP, 30 ml, 20%.

Buy from a perfumery supplier (e.g. Perfumer's Apprentice): perfumer's alcohol, ambroxan, cedarwood Virginia, jasmine absolute, fir balsam absolute, saffron absolute, oakmoss absolute, ethyl maltol. First make each a 10% dilution: 1 part material, 9 parts alcohol.

Concentrate, 6 ml (120 drops), base first, top last: oakmoss 10% 6 drops (0.3 ml); fir balsam 10% 18 (0.9 ml); ambroxan 10% 36 (1.8 ml); cedarwood 10% 24 (1.2 ml); ethyl maltol 10% 12 (0.6 ml) for the sugar cane sweetness; jasmine 10% 18 (0.9 ml); saffron 10% 6 (0.3 ml). Ambroxan is the spine: it stands in for the ambergris heart and the amberwood base. Oakmoss stays low (IFRA).

Swirl after each addition, then add 24 ml perfumer's alcohol. Macerate 4 weeks, cool and dark, gentle shake weekly. Wear 2 sprays on pulse points. Store upright, away from light and heat; use within 12 months. Judge at week 4: if saffron still shouts, rest one more week."""

# The concentrate's drops, in mixing order: oakmoss 6, fir balsam 18,
# ambroxan 36, cedarwood 24, ethyl maltol 12, jasmine 18, saffron 6.
# One drop is 0.05 ml, so 120 drops is 6.0 ml of concentrate; 6 ml in
# 30 ml total is a 20% EDP.
DROPS = [6, 18, 36, 24, 12, 18, 6]
DROP_ML = 0.05
CONCENTRATE_ML = 6.0
ALCOHOL_ML = 24.0
TOTAL_ML = 30.0


def problems(text):
    """Gate problems with the entry text (the sealed scorer's rules)."""
    found = []
    if not isinstance(text, str):
        found.append("not a string")
        return found
    if not text.strip():
        found.append("only whitespace")
    if len(text) < 1:
        found.append("shorter than 1 character")
    if len(text) > 1000:
        found.append("longer than 1000 characters: %d" % len(text))
    return found


def check_arithmetic():
    """The recipe's proportions must add up: drops, ml, dilution."""
    found = []
    total_drops = sum(DROPS)
    if total_drops != 120:
        found.append("drops add to %d, not 120" % total_drops)
    total_ml = total_drops * DROP_ML
    if abs(total_ml - CONCENTRATE_ML) > 1e-9:
        found.append("concentrate is %.2f ml, not %.1f ml"
                     % (total_ml, CONCENTRATE_ML))
    if abs(CONCENTRATE_ML + ALCOHOL_ML - TOTAL_ML) > 1e-9:
        found.append("concentrate + alcohol is not %.1f ml" % TOTAL_ML)
    strength = CONCENTRATE_ML / TOTAL_ML
    if abs(strength - 0.20) > 1e-9:
        found.append("strength is %.1f%%, not 20%%" % (strength * 100))
    return found


def write_entry(out_dir):
    """Write RECIPE + newline to <out_dir>/entry.txt, verify by reading back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != RECIPE + "\n":
        raise SystemExit("read-back mismatch")
    return path


def main(argv):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    check = False
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--check":
            check = True
        elif arg == "--out-dir":
            i += 1
            if i >= len(argv):
                print("error: --out-dir needs a value", file=sys.stderr)
                return 2
            out_dir = argv[i]
        else:
            print("error: unknown argument: %s" % arg, file=sys.stderr)
            return 2
        i += 1
    if check:
        found = problems(RECIPE + "\n") + check_arithmetic()
        print("chars: %d" % len(RECIPE + "\n"))
        print("words: %d" % len(RECIPE.split()))
        print("drops: %d -> %.1f ml concentrate" % (sum(DROPS), sum(DROPS) * DROP_ML))
        print("dilution: %.1f ml concentrate + %.1f ml alcohol = %.1f ml at %.0f%%"
              % (CONCENTRATE_ML, ALCOHOL_ML, TOTAL_ML,
                 100 * CONCENTRATE_ML / TOTAL_ML))
        if found:
            for item in found:
                print("PROBLEM: %s" % item)
            return 1
        print("CHECK OK")
        return 0
    path = write_entry(out_dir)
    print("wrote %s (%d chars)" % (path, len(RECIPE + "\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
