"""Entry for make.fun mini 'Wallet Horoscopes for Next Week'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is a wallet horoscope for next week: Mercury retrograde, a sideways portfolio, and chart-refreshing disguised as research.
"""

ENTRY = 'Mercury retrograde, portfolio sideways: this week you refresh the chart, feel nothing, and call it research.'


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
