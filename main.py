"""Entry for make.fun mini 'The Easiest Bounty in the World'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is exactly one word, chosen well.
"""

ENTRY = "petrichor"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
