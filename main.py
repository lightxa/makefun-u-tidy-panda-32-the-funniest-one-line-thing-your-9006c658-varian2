"""Write the laptop's final one-line entry."""

from pathlib import Path


LINE = "You opened 47 Chrome tabs at 1% battery, so legally this is a murder."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
