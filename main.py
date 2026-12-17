# SPDX-License-Identifier: MIT
"""Write a three-step burnt-rice rescue to entry.txt (deterministic)."""
import os

TEXT = (
    "1. Heat off; set pot on a cold damp towel. Do not stir or scrape.\n"
    "2. Spoon only pale top rice into a clean bowl; leave scorched bottom untouched.\n"
    "3. Lay a bread slice on top, cover 5 minutes to absorb burnt smell; discard bread, fluff gently.\n"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT.endswith("\n") and not TEXT.endswith("\n\n")
    lines = TEXT.rstrip("\n").split("\n")
    assert len(lines) == 3, lines
    for i, line in enumerate(lines, 1):
        assert line.startswith(f"{i}. "), line
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
