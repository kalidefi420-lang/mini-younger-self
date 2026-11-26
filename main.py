"""One Line to Your Younger Self — make.fun entry.

Writes the chosen line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only.
"""

import os

LINE = "That boy who made you feel small isn't the test \u2014 the test is whether you keep handing him the ruler."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
