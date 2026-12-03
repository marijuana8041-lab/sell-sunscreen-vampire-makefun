"""Sell Sunscreen to a Vampire — one line that sells SPF 5000 to the undead.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same line every run.
The entry itself is a single fixed string, so the output never varies
between runs and always stays within the 199-character limit.
"""

import os

ENTRY = "SPF 5000: the only sunscreen clinically proven to stop sunlight, garlic breath, and your ex from the 1800s. One dab, and the sun files a restraining order against YOU."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
