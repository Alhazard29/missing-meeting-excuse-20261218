"""Entry for the missing-meeting excuse bounty.

Writes one sentence (at most 20 words, at most 150 characters) to
/output/entry.txt, creating the output directory if needed. The
directory itself is never chmodded: the grader owns it.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, Greg said it was cancelled at 9:11, then texted "
    "'thoughts and prayers' from inside the meeting."
)
MAX_WORDS = 20
MAX_CHARS = 150


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the brief."""
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"expected 1-{MAX_WORDS} words, got {len(words)}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"expected 1-{MAX_CHARS} chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("expected exactly one sentence ending in a period")
    return text


def main() -> None:
    text = validate(EXCUSE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8", newline="\n")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
