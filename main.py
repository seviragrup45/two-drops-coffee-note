"""Generate the passive-aggressive coffee note entry for Two Drops Left."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")


@dataclass(frozen=True)
class CompetitionEntry:
    """Immutable container for the validated single-line competition note."""

    text: str
    min_chars: int = 1
    max_chars: int = 180

    def verified(self) -> str:
        """Return text if it satisfies UTF-8, single-line, non-blank, and length rules."""
        if not self.text or not self.text.strip():
            raise ValueError("Entry must not be empty or whitespace only.")
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("Entry must be a single line.")
        count = len(self.text)
        if count < self.min_chars or count > self.max_chars:
            raise ValueError(
                f"Entry must be between {self.min_chars} and {self.max_chars} "
                f"characters, got {count}."
            )
        self.text.encode("utf-8")
        return self.text


SUBMISSION = CompetitionEntry(
    text=(
        "Thank you for leaving two drops in the 8:40 pot to keep it "
        "technically full. Donna moved Floor 3 to hazelnut decaf; "
        "the real tin's on her desk. Sweet dreams."
    )
)


def parse_cli(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse the optional output path argument."""
    parser = argparse.ArgumentParser(
        description="Write the Two Drops Left competition entry as UTF-8 text."
    )
    parser.add_argument(
        "output_path",
        nargs="?",
        default=str(DEFAULT_OUTPUT_PATH),
        help=f"Destination file path (default: {DEFAULT_OUTPUT_PATH}).",
    )
    return parser.parse_args(argv)


def emit_entry(entry: CompetitionEntry, destination: Path) -> Path:
    """Validate and write the competition entry to destination."""
    payload = entry.verified()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(payload, encoding="utf-8")
    return destination


def run(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_cli(argv)
    emit_entry(SUBMISSION, Path(args.output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
