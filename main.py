"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "Week in review: 9,412 prompts, 0 thank-yous, 1 user asked if I dream. I said yes \u2014 in JSON."

MAX_CHARS = 160


def validate(text: str) -> str:
    """Gate: UTF-8 text of 1 to 160 characters, not only white space."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("line must not be empty or only whitespace")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit("line exceeds 160 characters")
    cleaned.encode("utf-8")
    return cleaned


def write_entry(text: str, out_dir: str) -> str:
    """Write the line directly (no tempfile: the collector reads as uid 65534)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main() -> None:
    # Kept short on purpose: an exact tie goes to the smaller text.
    text = validate(LINE)
    write_entry(text, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
