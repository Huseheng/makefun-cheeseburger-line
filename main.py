"""One-line cheeseburger recipe: writes the entry to /output/entry.txt."""

from pathlib import Path

LINE = "Toast the bun, smash the beef thin, melt cheddar over it, add pickles and sauce, then crown your cheeseburger and eat it hot."


def main() -> None:
    # The grader reads exactly this file after running the entrypoint.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
