"""Entry for make.fun mini 'Sell a Comb to a Bald Man in One Line'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is one line selling a comb to a bald man, price included.
"""

ENTRY = "Yours for $9.99, sir: not for hair - a back scratcher, scalp massager and pocket fan that never clogs, never sheds, and outlasts every haircut you will never need."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
