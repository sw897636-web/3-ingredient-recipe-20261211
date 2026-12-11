#!/usr/bin/env python3
"""Pick one short recipe line: three humble ingredients, one technique
that makes the plate feel like it came off a priced menu."""

import os
import re

LIMIT = 160

# Each draft names exactly three things you can buy anywhere, then spends
# its remaining characters on method: weights, a clock, a visible cue.
CANDIDATES = [
    "400g mushrooms, 40g butter, 4 thyme sprigs: dry-sear halved, "
    "cut-side down, untouched 6 min till deep gold; whisk butter+thyme "
    "to foam, baste 60s. A $30 side.",
    "Mushrooms, butter and thyme: fry the mushrooms hard, add foaming "
    "butter, spoon it over, and serve like a restaurant would.",
    "500g potatoes, 50g butter, 2 garlic cloves: crush, crisp the edges "
    "12 min, gloss with garlic butter. Tastes fancy.",
    "3 eggs, 30g butter, chives: stir low and slow 4 min till just set, "
    "fold once, shower with chives. Hotel breakfast.",
    "400g carrots, 20g honey, 1 tsp cumin: roast 25 min till the edges "
    "char, glaze twice. Sweet, dark, dinner-party ready.",
]


def score(line):
    """Reward the things a hungry reader can picture and repeat."""
    points = 0
    if len(line) <= LIMIT:
        points += 4
    else:
        points -= 10
    # Gram weights and counts make the recipe reproducible at home.
    points += 2 * len(re.findall(r"\d+g\b", line))
    points += len(re.findall(r"\b\d+ (?:thyme|garlic|eggs)\b", line))
    # A clock and a colour cue beat vague words like "until done".
    points += 2 * len(re.findall(r"\d+\s*(?:min|s)\b", line))
    for cue in ("deep gold", "foam", "untouched", "cut-side down", "baste"):
        if cue in line:
            points += 2
    # A price tag in the closer states the upgrade instead of labelling it.
    if re.search(r"\$\d+", line):
        points += 5
    for vague in ("fancy", "like a restaurant", "dinner-party"):
        if vague in line:
            points -= 3
    return points


def main():
    # Highest score wins; ties go to the shorter line, so repeated runs
    # always land on the same entry.
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c), len(c)))
    best = ranked[0]
    assert len(best) <= LIMIT, len(best)
    assert score(best) > score(ranked[1]), "winner must be unambiguous"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(best + "\n")


if __name__ == "__main__":
    main()
