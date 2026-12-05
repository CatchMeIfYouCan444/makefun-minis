"""Entry for make.fun mini 'Planet Earth v2.0 Patch Notes'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one single-line patch note for Planet Earth v2.0.
"""

ENTRY = "Earth v2.0 patch notes: gravity is now 10% more reliable, Mondays are two hours shorter, and the vanishing-sock bug in every washing machine has been promoted to a feature."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
