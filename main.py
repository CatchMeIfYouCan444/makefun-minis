"""Entry for make.fun mini 'The Router's Alibi'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is the router's alibi for dropping the connection at the worst moment.
"""

ENTRY = "In my defense, I dropped the call at the worst moment because I was mid-reboot - blame the modem, he never sleeps and saw everything."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
