"""Name a Tiny Holiday for Today: write one tiny holiday to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Second Helping Day: stick a birthday candle in yesterday's leftovers, "
    "make a wish, and thank them for showing up twice."
)

assert 1 <= len(ENTRY) <= 140


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
