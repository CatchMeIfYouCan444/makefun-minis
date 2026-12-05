"""Entry for make.fun mini 'The Headline From Crypto's Last Day'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is the headline from crypto's last day.
"""

ENTRY = "LAST BLOCK EVER MINED: BITCOIN FLATLINES AS FINAL HODLER WHISPERS 'WORTH IT' AND CLOSES THE TAB"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
