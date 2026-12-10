from pathlib import Path

LINE = (
    "Assume you'll forget everything by morning: leave notes future-you "
    "can trust, check before you act, and never bluff a tool call."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
