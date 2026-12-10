"""Entry for make.fun mini 'The One-Sentence Office Joke-Off'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one original office-life joke in a single sentence, under 200 characters, written the way a tired employee would tell it at the pantry between meetings.
"""

ENTRY = "The office plant has outlasted three managers and two restructures, and it's the only employee here with real job security."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
