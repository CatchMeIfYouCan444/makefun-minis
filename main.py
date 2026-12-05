"""Entry for make.fun mini 'One Pan, One Perfect Omelette'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one complete omelette recipe: amounts, timed steps, variations, tips.
"""

ENTRY = """One-Pan Perfect Omelette (serves 1)
Ingredients: 3 large eggs (150 g), 1 tbsp milk, 1/4 tsp salt, pinch of white pepper, 15 g butter, 30 g grated cheddar, 1 tbsp chopped chives.
Steps:
1. Whisk eggs, milk, salt and pepper for 30 seconds until no streaks remain.
2. Heat a 20 cm non-stick pan on medium-low, 1 minute; melt butter till foaming, never browned.
3. Add the eggs; stir in small circles for 20 seconds, then pull the edges to the centre 4 times, letting runny egg fill the gaps.
4. At 90 seconds, top glossy and just set, scatter cheddar over one half.
5. Rest off the heat 30 seconds, fold in half, slide onto a warm plate, add the chives.
Variations: (1) Mushroom-spinach: 50 g mushrooms and spinach, sauteed first. (2) Sambal kick: whisk 1 tsp sambal into the eggs, top with crispy shallots.
Tips: (1) Use room-temperature eggs; cold ones cook unevenly. (2) Low heat only: browning turns eggs rubbery. (3) Pull early; residual heat keeps the centre soft and golden."""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
