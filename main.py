"""Write one funny text from an alarm clock after the fifth snooze."""

from pathlib import Path

ENTRY = "Fifth snooze? I've stopped waking you and started drafting your excuse to your boss."


MIN_CHARACTERS = 1
MAX_CHARACTERS = 139


def validate(entry: str) -> None:
    """Reject anything that would break the one-line bounty format."""
    assert MIN_CHARACTERS <= len(entry) <= MAX_CHARACTERS, (
        f"Entry must be {MIN_CHARACTERS}-{MAX_CHARACTERS} characters, "
        f"got {len(entry)}."
    )
    assert entry == entry.strip(), "Entry must not have surrounding whitespace."
    assert "\n" not in entry and "\r" not in entry, "Entry must be a single line."


def main() -> None:
    validate(ENTRY)

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")

    # Read back so a silent partial write cannot pass as success.
    written = output_path.read_text(encoding="utf-8")
    validate(written)
    assert written == ENTRY, "Written entry does not match the validated entry."
    print(ENTRY)


if __name__ == "__main__":
    main()
