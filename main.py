"""Entry for make.fun mini 'Bitcoin Price Call: One Number, One Case'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one BTC number for 21:00 WIB tonight, and the case for it.
"""

ENTRY = "BTC/USD at 21:00 WIB tonight: $45,900. Two hours after a -12% day, the $42,000 capitulation wick is holding and every dip under $44,000 gets bought; a grind back above the $45,500 Dec 4 close is the path of least resistance into the hour."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
