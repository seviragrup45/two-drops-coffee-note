"""Emit the competition entry for Two Drops Left: The Passive-Aggressive Coffee Machine Note."""

from pathlib import Path
import sys

DEFAULT_DESTINATION = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 180

ENTRY = (
    "Warm thanks for leaving two drops in the 9:02 pot—clever loophole. "
    'I decanted them into the "Team Player" mug for your 1:1 with Janet. '
    "Stay hydrated."
)


def validate_entry(text: str) -> str:
    """Confirm the entry meets UTF-8, non-blank, and length bounds."""
    if not isinstance(text, str):
        raise TypeError("Entry text must be a string.")
    if not text.strip():
        raise ValueError("Entry text cannot be empty or whitespace only.")
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry length {length} is outside allowed bounds ({MIN_CHARS}-{MAX_CHARS})."
        )
    text.encode("utf-8")
    return text


def write_entry(destination: Path, text: str) -> Path:
    """Validate and write the UTF-8 entry text, creating parent directories if needed."""
    cleaned = validate_entry(text)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(cleaned, encoding="utf-8")
    return destination


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print(f"Usage: {Path(sys.argv[0]).name} [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_DESTINATION
    write_entry(target, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
