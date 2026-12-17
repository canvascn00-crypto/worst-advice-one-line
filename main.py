"""Emit the competition one-liner to the expected output location."""

from pathlib import Path

# Fixed entry wording: preserve every character, add no trailing newline.
ADVICE_LINE = (
    "Grandma said gasoline takes paint off anything — one spark later "
    "it had taken the paint, my eyebrows, and my $600 deposit."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ADVICE_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
