import os

# A tiny holiday for the lid that has never fit anything.
LINE = (
    "The Feast of the Warped Tupperware: bury one lid that fits "
    "nothing in a houseplant, and forgive the drawer."
)


def entry_line():
    """Return the holiday name and its one small ritual."""
    return LINE


def main():
    """Write the tiny holiday where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
