"""Write the empty-mug text for the make.fun bounty
"What an Empty Coffee Cup Would Text You at 3 PM".

The mug texts like a neglected coworker filing a status report:
empty since noon, its ring stain drying, its dignity fading.
The refill plea carries a deadline with a punchline — commit to
the backup career of pencil holder — so the begging, the desk
evidence, and the joke all land in one tight message well
inside the character limit.
"""

import os

TEXT = (
    "3 PM. Empty since noon, ring stain drying, dignity fading. "
    "Refill me before I commit to my backup career: pencil holder."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the text unchanged if it obeys the brief, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("the text must be exactly one line")
    if not line.strip():
        raise ValueError("the text must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the text is {len(line)} chars, over {MAX_CHARS}")
    if "http" in line or "www." in line:
        raise ValueError("the text must not contain a link")
    for anchor in ("3 PM", "Empty since noon", "ring stain", "Refill me", "pencil holder"):
        if anchor not in line:
            raise ValueError(f"the text lost its anchor: {anchor}")
    return line


def main() -> None:
    """Write the mug's text to entry.txt in the output directory."""
    line = check(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
