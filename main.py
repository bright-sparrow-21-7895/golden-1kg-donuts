"""Donut Duel entry point: assemble the 1-kg donut recipe and save it.

The recipe text is stored here in named parts (title, ingredients,
numbered method steps, toppings, tips) and joined with newlines by
build_entry(), so the saved file reads exactly like a recipe card.
Running this program writes the finished entry to /output/entry.txt.
The assembled text stays inside the bounty's 1,000-character limit.
"""

import os

TITLE = "Golden 1-kg Donuts: Soft, Fluffy, Never Greasy"
YIELD_LINE = "Makes 28 donuts."
INGREDIENTS = (
    "1 kg high-protein flour, 11 g instant yeast, 110 g sugar, 18 g salt, "
    "3 eggs (150 g), 360 ml warm milk (40°C), 80 g soft butter."
)

# Method steps, in the order a cook actually performs them.
METHOD_STEPS = [
    "1. Bloom yeast + 1 tbsp sugar in warm milk, 5 min till foamy.",
    "2. Mix flour, sugar, salt; add eggs and yeast milk; knead 8 min till smooth.",
    "3. Knead in butter bit by bit, 8–10 min till paper-thin stretch; rest 10 min to relax strong gluten.",
    "4. Proof 60–75 min at 26–28°C till doubled.",
    "5. Roll 12 mm, cut 9 cm rings; proof 30–40 min till puffy (poke springs back slowly).",
    "6. Fry at 175°C, 60–75 sec a side, till deep golden; drain 5 min.",
]

TOPPINGS = (
    "Toppings: (1) Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; "
    "dip warm. (2) Cinnamon sugar: toss warm donuts in 100 g sugar + 2 tsp cinnamon."
)

TIPS = (
    "Tips: (1) Hold oil at 175°C: cooler = greasy, hotter = raw inside. "
    "(2) Never over-proof past 40 min or rings collapse in oil. "
    "(3) Glaze warm, store airtight; reheat 10 sec in microwave for just-fried softness."
)


def build_entry():
    """Join every recipe part with single newlines into the entry text."""
    parts = [TITLE, YIELD_LINE, INGREDIENTS]
    parts.extend(METHOD_STEPS)
    parts.append(TOPPINGS)
    parts.append(TIPS)
    return "\n".join(parts)


def main():
    # Build first, write second: a failed length check must never
    # leave a partial or oversized entry behind in /output.
    entry = build_entry()
    # The bounty caps entries at 1,000 characters; fail loudly if exceeded.
    assert 1 <= len(entry) <= 1000, f"entry must be 1-1000 chars, got {len(entry)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
