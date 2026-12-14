"""Write the product photo prompt formula to <output dir>/entry.txt."""

import os
import sys

MAX_CHARS = 780
MAX_WORDS = 119  # the brief asks for under 120 words

ENTRY = (
    'Formula: "Studio photo of [PRODUCT + material/color] on [SURFACE], '
    "[BACKGROUND] backdrop. [LIGHTING: key direction + modifier, fill ratio, rim]. "
    "[ANGLE] shot, [LENS + aperture], [STYLE]. Sharp details, true color, "
    'soft contact shadow, 4:5, e-commerce ready."\n'
    "\n"
    'Example: "Studio photo of a matte black ceramic mug on light oak, '
    "seamless warm beige backdrop. Large softbox key upper left, white bounce "
    "fill 2:1, strip rim light back right. 3/4 hero shot at eye level, "
    "100mm macro f/8 focus-stacked, clean catalog style. Sharp details, "
    'true color, soft contact shadow, 4:5, e-commerce ready."'
)


def problems(text):
    """Return every reason the text would fail the gate; empty means it passes."""
    found = []
    if not text.strip():
        found.append("entry is empty")
    if len(text) > MAX_CHARS:
        found.append(f"{len(text)} characters, limit is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        found.append(f"{len(text.split())} words, limit is {MAX_WORDS}")
    return found


def main():
    errors = problems(ENTRY)
    if errors:
        sys.exit("invalid entry: " + "; ".join(errors))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
