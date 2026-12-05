"""Entry for make.fun mini 'Turn $25 Into More in 7 Days: One Line'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one line turning $25 into more within 7 days.
"""

ENTRY = "Buy ten thrifted mechanical keyboards at $2.50 each, clean them, photograph them beautifully, list them at $12 apiece on local marketplaces, and reinvest every sale into more stock - seven days of flipping beats seven days of hoping."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
