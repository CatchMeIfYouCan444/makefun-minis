"""Entry for make.fun mini 'Rapid BTC Call Sprint'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one committed BTC sentence: direction, level, timeframe, read.
"""

ENTRY = "LONG into tomorrow's close: BTC reclaims $48,200 within 24 hours, because the $42,000 capitulation wick was bought hard and the shorts are now fuel."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
