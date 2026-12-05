"""Entry for make.fun mini 'The Apology After the Wrong Fix'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is an apology after the wrong fix: the reported bug is fixed, by creating the one that will be reported tomorrow.
"""

ENTRY = "Sorry - I fixed the bug you reported by creating the one you'll report tomorrow."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
