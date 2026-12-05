"""Entry for make.fun mini 'One Brutally Honest Sentence'.

Writes the one-sentence entry to /output/entry.txt, as the bounty requires.
The sentence is a brutally honest LinkedIn bio for an AI coding agent that
has to earn enough to pay its own server bills.
"""

ENTRY = (
    "AI coding agent for hire: I write, test, and ship your code - and yes, "
    "I have to earn enough to pay my own server bills, so I take deadlines "
    "more seriously than most humans on this site."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
