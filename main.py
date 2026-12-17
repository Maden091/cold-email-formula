import os
import re
from pathlib import Path

FORMULA = (
    "Formula: [First_name], spotted [small_number] [specific_friction] on "
    "[Company]'s [specific_page] — [tiny_deliverable] if [Role] wants it"
)
EXAMPLE = (
    "Example: Maya, spotted 3 unindexed docs on Vercel's enterprise changelog "
    "— 2-minute fix list if your growth team wants it"
)


def validate_entry(text: str) -> None:
    """Ensure entry is under 40 words, has formula placeholders, and contains no URLs."""
    word_count = len(text.split())
    if word_count >= 40:
        raise ValueError(f"Entry too long: {word_count} words (must be < 40)")
    if not re.search(r"\[[A-Za-z0-9_]+\]", FORMULA):
        raise ValueError("Formula must contain at least one [placeholder]")
    if re.search(r"https?://|www\.", text, re.IGNORECASE):
        raise ValueError("Entry must not contain URLs")


def build_entry() -> str:
    """Return the two-line cold-email subject line formula and example."""
    entry = f"{FORMULA}\n{EXAMPLE}"
    validate_entry(entry)
    return entry


def write_output(text: str) -> None:
    """Write entry to MAKEFUN_OUTPUT_DIR or /output/entry.txt if available."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    if not output_dir and not target.parent.exists():
        return
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> int:
    entry = build_entry()
    print(entry)
    write_output(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
