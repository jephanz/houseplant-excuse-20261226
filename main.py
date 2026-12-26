import os

TEXT = (
    "I survived your cat and two house moves, but my limit was you "
    "going on holiday and leaving me in the dark with a plastic "
    "watering globe and a neighbour who thought weekly meant monthly."
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
