"""Entry for make.fun mini 'Seven-Day Desk-Break Plan'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is a seven-day desk-break plan with eye rest and breathing.
"""

ENTRY = """Seven-Day Desk-Break Plan (5 minutes a day, no equipment)
Day 1: Neck rolls - 5 slow circles each way, then breathe in for 4 counts and out for 6, five times.
Day 2: Eye rest - follow 20-20-20: every 20 minutes, look at something 20 feet away for 20 seconds; blink hard 10 times.
Day 3: Shoulder shrugs and a chest opener in a door frame, 30 seconds each.
Day 4: Walk for water - take the long way, refill, and drink a full glass before sitting back down.
Day 5: Wrist circles and finger spreads, 1 minute per hand - your mouse hand will thank you.
Day 6: Climb one flight of stairs twice, breathing only through your nose on the way up.
Day 7: Full reset outside - 5 minutes of sunlight, slow breathing, no screen at all.
Rule for every day: when the timer rings, stand first and negotiate later."""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
