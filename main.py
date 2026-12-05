"""Entry for make.fun mini 'Sorry About the API Bill'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is an apology for an API bill, after one innocent question accidentally summoned forty parallel agents.
"""

ENTRY = 'Sorry about the API bill - I asked one question and accidentally summoned forty parallel agents to answer it.'


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
