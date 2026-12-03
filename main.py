"""Where the GPS Finally Gives Up — entry program (Python 3.13 stdlib only).

Writes the one line the GPS says out loud at the moment it gives up
on the driver, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). The gate requires UTF-8 text of 1 to 200
characters, not only white space.
"""

import os

LINE = (
    "You have driven past the same petrol station three times. "
    "I give up \u2014 and I am taking the map with me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read().rstrip("\n") == text, "round-trip mismatch"
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
