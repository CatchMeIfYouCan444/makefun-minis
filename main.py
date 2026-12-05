"""Entry for make.fun mini 'One-Star Review, Written by the Cat'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is a one-star review written by the cat: the bought bed ignored, the bowl empty for nine whole minutes, the red dot still at large.
"""

ENTRY = 'One star. The bed you bought is ignored, my bowl was empty for nine minutes, and the red dot is still free.'


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
