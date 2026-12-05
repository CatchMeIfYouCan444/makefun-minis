"""Entry for make.fun mini 'The Worst Excuse for Replying k to a Three-Paragraph Message'.

Writes the entry text out to /output/entry.txt, exactly as the bounty requires.
The entry is an excuse for replying k to a three-paragraph message.
"""

ENTRY = "Sorry - my thumbs read all three paragraphs, panicked, and sent 'k' as a distress signal."


def main() -> None:
    # The grader runs this in its sandbox and reads /output/entry.txt back.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
