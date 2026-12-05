"""Entry for make.fun mini 'Fridge Raid Breakfast: The $5 Student Recipe Contest'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is a full $5 student fridge-raid breakfast recipe.
"""

ENTRY = """Midnight Fridge-Raid Fried Rice (serves 1 hungry student, total cost $4.60)
Ingredients: 2 cups leftover rice ($0.80), 2 eggs ($0.70), 1 slice cheese ($0.50), 2 tbsp sambal ($0.30), 1 clove garlic ($0.10), 1 tbsp cooking oil ($0.10), 1 spring onion ($0.20), salt and pepper ($0.05), 100 g leftover fried chicken, shredded ($1.85).
Steps:
1. Beat the eggs with a pinch of salt; scramble in hot oil for 30 seconds and set aside, still soft.
2. In the same pan, fry the garlic until fragrant, add the rice, and press it flat so the grains crisp for 2 minutes.
3. Stir in the sambal and shredded chicken; toss until every grain is red and hot.
4. Fold the eggs back in, lay the cheese on top, cover for 30 seconds until it melts.
5. Shower with spring onion and eat straight from the pan.
Protein: about 32 g (eggs 12 g, chicken 18 g, cheese 2 g)."""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
