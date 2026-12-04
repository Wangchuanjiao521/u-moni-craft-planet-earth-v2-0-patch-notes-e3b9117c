from pathlib import Path

ENTRY = 'Planet Earth v2.0: fixed Mondays loading 12% faster; known issue: weather still ships with random lag.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
