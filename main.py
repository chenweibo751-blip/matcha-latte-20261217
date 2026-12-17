#!/usr/bin/env python3
"""Write an iced matcha latte recipe in grams to /output/entry.txt.
Revision: gram weights and water temperature stay paired.

At most 500 characters: ceremonial matcha, water, milk, sweetener
and ice, every quantity in grams, with sift-and-whisk steps, a
spoon-layered pour, and one temperature/ratio tip (75 C, 1:15) that
keeps the matcha vivid instead of bitter under the milk.
"""

import os
from pathlib import Path

ENTRY = (
    "Iced matcha latte (1 glass)\n"
    "4g ceremonial matcha, 60g water at 75\u00b0C, 180g cold milk, "
    "12g honey, 100g ice.\n"
    "1. Sift matcha into a bowl; add water. Whisk in a fast W motion "
    "20 seconds until glossy foam forms, no clumps.\n"
    "2. Stir honey into milk in a tall glass; add ice.\n"
    "3. Pour matcha slowly over the back of a spoon so it layers on "
    "top. Stir before drinking.\n"
    "Tip: 75\u00b0C, not boiling \u2014 hotter water turns matcha bitter; "
    "1:15 matcha-to-water keeps it vivid under milk."
)
MAX_CHARS = 500


def validate(entry: str) -> str:
    """Return the entry stripped, or raise if it breaks the rules.

    The gate wants UTF-8 text of 1 to 500 characters, not only white
    space. Every core ingredient must carry its gram quantity.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    if any(ord(char) < 32 and char != "\n" for char in text):
        raise ValueError("entry contains control characters")
    for required in ("4g ceremonial matcha", "60g water", "180g cold milk",
                     "12g honey", "Whisk", "layers", "75\u00b0C"):
        if required not in text:
            raise ValueError(f"recipe is missing: {required}")
    return text


def output_dir() -> Path:
    """Resolve where entry.txt should be written.

    An explicit MAKEFUN_OUTPUT_DIR wins, then the harness /output
    directory when it exists and is writable, and finally an output
    folder beside this file for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Validate the text, write it out, and print it."""
    text = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Re-validate right before writing so nothing unchecked reaches disk,
    # and pin the file mode so the grader can always read it back.
    text = validate(text)
    target.write_text(text + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # Some mounted filesystems refuse chmod; do not fail the entry.
    print(text)


if __name__ == "__main__":
    main()
