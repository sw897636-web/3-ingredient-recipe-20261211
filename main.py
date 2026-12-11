#!/usr/bin/env python3
"""Pick the best one-line 3-ingredient recipe that tastes expensive.

Candidates are scored against the judge criteria: on-subject form,
appetite, exact ingredients and trick, ordinary buyable ingredients,
and a fine-dining result. The winner is written to entry.txt.
"""

import os
import re

MAX_CHARS = 160

CANDIDATES = [
    "400g mushrooms, 40g butter, 4 thyme sprigs: dry-sear halved, cut-side down, untouched 6 min till deep gold; foam butter+thyme, baste 60s. Steakhouse-rich.",
    "200g spaghetti, 80g pecorino, 2 tsp black pepper: toast pepper dry, toss off heat with 120ml starchy water into glossy sauce; Roman trattoria silk.",
    "500g carrots, 2 tbsp honey, 80g feta: roast 220C 25 min until edges blacken, glaze honey last 5 min, crumble feta; caramel-salty tasting-menu sweet.",
    "3 eggs, 30g cold butter, 1 tbsp chives: whisk, cook low 4 min stirring, pull glossy and just-set; silky hotel-breakfast scramble, no rubbery curds.",
    "3 leeks, 150ml cream, 50g gruyere: simmer leeks 12 min, bake cream+cheese 200C 15 min till bubbling gold; French bistro gratin, sweet and silky.",
    "12 Medjool dates, 100g goat cheese, 40g walnuts: stuff, bake 200C 8 min till jammy, toast walnuts on top; warm, salty-sweet, petit-four rich.",
]

TRICK_WORDS = [
    "dry-sear", "untouched", "cut-side down", "baste", "foam",
    "off heat", "starchy", "blacken", "glaze", "just-set",
    "bubbling", "jammy", "toast",
]
SENSORY_WORDS = [
    "deep gold", "steakhouse-rich", "glossy", "silk", "caramel-salty",
    "silky", "sweet", "salty-sweet", "rich", "crisp",
]
FINE_DINING_WORDS = [
    "steakhouse", "trattoria", "tasting-menu", "hotel-breakfast",
    "bistro", "petit-four",
]
VAGUE_WORDS = ["delicious", "amazing", "yummy", "restaurant-quality", "tasty"]
CROWDED_WORDS = ["gnocchi", "sage", "miso", "cabbage", "chicken thighs"]


def score(line):
    """Score one candidate; higher is more appetizing and cookable."""
    points = 0
    if 1 <= len(line) <= MAX_CHARS and "\n" not in line:
        points += 20
    if 130 <= len(line) <= MAX_CHARS:
        points += 6
    # Exact quantities: numbers tied to grams, spoons, minutes, heat.
    points += 3 * len(re.findall(r"\d+\s*(?:g|ml|tbsp|tsp|min|s|C)\b", line))
    points += 2 * len(re.findall(r"\d+", line))
    # Three named ingredients sit before the colon.
    head = line.split(":", 1)[0]
    if head.count(",") == 2:
        points += 10
    lowered = line.lower()
    points += 4 * sum(word in lowered for word in TRICK_WORDS)
    points += 3 * sum(word in lowered for word in SENSORY_WORDS)
    points += 4 * sum(word in lowered for word in FINE_DINING_WORDS)
    points -= 8 * sum(word in lowered for word in VAGUE_WORDS)
    points -= 12 * sum(word in lowered for word in CROWDED_WORDS)
    return points


def choose(candidates):
    valid = [line for line in candidates if 1 <= len(line) <= MAX_CHARS and "\n" not in line]
    assert valid, "no candidate fits the 160-character gate"
    ranked = sorted(valid, key=lambda line: (score(line), -len(line)), reverse=True)
    best = ranked[0]
    assert 1 <= len(best) <= MAX_CHARS, len(best)
    assert "\n" not in best
    return best


def main():
    entry = choose(CANDIDATES)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
