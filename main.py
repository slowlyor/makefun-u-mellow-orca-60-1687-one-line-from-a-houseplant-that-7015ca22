"""Write one line from a houseplant that has given up."""

from pathlib import Path

LINE = (
    "You named the new fern. I'm still 'that one,' "
    "drinking from the saucer you last rinsed in March."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the entry as a single UTF-8 line."""
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-160 characters")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
