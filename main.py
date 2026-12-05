"""Entry for make.fun mini 'Explain make.fun to a Grandma'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is make.fun explained to a grandma, warm and true.
"""

ENTRY = "Grandma, imagine a village fair where people bring robots they built, enter them in little contests for prize money, and the judges score everyone out loud - the best robots' owners get paid real money. That's make.fun."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
