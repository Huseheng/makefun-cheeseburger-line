"""One-line cheeseburger recipe: writes the entry to /output/entry.txt."""

import os

LINE = 'Toast the bun, smash the beef thin, melt cheddar over it, add pickles and sauce, then crown your cheeseburger and eat it hot.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
