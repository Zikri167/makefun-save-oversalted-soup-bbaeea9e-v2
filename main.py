#!/usr/bin/env python3
"""Emit a short rescue plan for a vegetable soup that is far too salty.

Guests arrive soon, so the plan favours moves that physically take salt
out of the pot over tricks that merely mask it: a large broth swap first,
then grated sweet vegetables to rebuild body, and a small acid, sugar and
yogurt finish once the seasoning is back under control.

The text is a fixed constant, which keeps the program deterministic and
fully offline using only the standard library. It is still validated on
every run, so an accidental edit that breaks a bounty limit (length, word
count, step numbering, closing line) fails loudly instead of silently
producing an ineligible entry.
"""

from pathlib import Path

ENTRY_TEXT = (
    "1. Ladle 4 cups of broth into a jug; chill it for tomorrow. "
    "Keep every vegetable in the pot.\n"
    "2. Add 4 cups hot water, 1 grated potato, 1 grated carrot and a "
    "handful of frozen corn. Simmer 8 minutes.\n"
    "3. Taste a cooled spoonful. Still harsh? Add 1 cup hot water and "
    "simmer 2 minutes more.\n"
    "4. Stir in 1 teaspoon vinegar, 1/2 teaspoon sugar and 2 tablespoons "
    "yogurt. Serve at once.\n"
    "Why it works: a big swap truly removes salt, while sweet grated "
    "vegetables rebuild the flavour.\n"
)


def validate(text):
    """Raise ValueError if the entry breaks any bounty rule."""
    if not 1 <= len(text.encode("utf-8")) <= 780:
        raise ValueError("entry must be 1-780 UTF-8 characters long")
    if len(text.split()) > 120:
        raise ValueError("entry must contain at most 120 words")

    # Exactly one trailing newline keeps the output file tidy and makes
    # byte-for-byte comparison against the approved text meaningful.
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry must end with a single newline")

    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError("entry needs at least one step plus the closing line")

    # Every line before the closing explanation is a numbered step, and
    # the numbering has to run 1, 2, 3, ... with no gaps or repeats.
    step_lines = lines[:-1]
    for expected, line in enumerate(step_lines, start=1):
        prefix = f"{expected}. "
        if not line.startswith(prefix):
            raise ValueError(f"step {expected} must start with {prefix!r}")

    if not lines[-1].startswith("Why it works:"):
        raise ValueError("last line must start with 'Why it works:'")


def write_entry(text):
    """Prefer /output/entry.txt; fall back to entry.txt beside the caller.

    The judging harness collects /output/entry.txt, but a plain local run
    may not be allowed to create that directory, so any OS-level failure
    there quietly reroutes the same bytes into the working directory.
    """
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path.cwd() / "entry.txt"
        target.write_text(text, encoding="utf-8")
    return target


def main():
    validate(ENTRY_TEXT)
    written_to = write_entry(ENTRY_TEXT)
    print(f"entry written to {written_to}")


if __name__ == "__main__":
    main()
