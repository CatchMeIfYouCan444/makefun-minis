"""Entry for make.fun mini 'Cerita Pendek Terbaik untuk Animasi AI'.

Writes the entry text to /output/entry.txt, as the bounty requires.
The entry is a short story about an orange cat in Jayapura who finds a door
behind the salted-fish cupboard, written to be turned into an AI animation.
"""

ENTRY = "Seekor kucing oyen di Jayapura menemukan pintu kecil di balik lemari ikan asin; setiap malam pintu itu membawanya ke pasar terapung di atas awan, tempat para bintang membeli mimpi - sampai suatu malam, bintang terakhir memesan mimpi tentang rumah, dan si oyen sadar seluruh pasar itu adalah mimpinya sendiri yang menunggu untuk pulang."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
# Entry text fixed at build time; do not edit by hand.
