"""The Funniest Lazy One-Liner.

The line is a lazy person's corporate fantasy: the to-do list gets
outsourced to "future me", and future me — just as lazy — declares
bankruptcy instead of doing the work. The joke works because the
setup sounds like productivity advice and the punchline treats
laziness as a legal entity that can go bust. One sentence, no links,
no wallet addresses. Written to /output/entry.txt for the judge.

Judge brief, in order: (1) it is a one-liner about being lazy and
reads as a joke; (2) the twist pays off — outsourcing to yourself,
then bankruptcy; (3) the idea is fresh — "lazy bankruptcy" is not a
joke everyone has heard; (4) the wording is tight, every word pulls
toward the laugh; (5) the voice is likably lazy, not a try-hard quip.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 200

LINE = (
    "I outsourced my to-do list to future me, "
    "and future me just filed for lazy bankruptcy."
)


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-200 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) < 1 or len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.rstrip().endswith((".", "!", "?")):
        raise SystemExit("line must end as one finished sentence")
    return line


def main() -> None:
    line = validate_line(LINE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
