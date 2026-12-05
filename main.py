"""Entry for make.fun mini 'Bitcoin Prediction Price Tomorrow'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one specific BTC price for tomorrow, and the reason.
"""

ENTRY = "$48,200 by tomorrow's close. The $42,000 wick on Dec 4 was capitulation, not continuation - it closed back at $45,500, and today held above it on falling volume. Dead-cat bounces after -25% weeks retrace to the first breakdown shelf: $48,200."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
