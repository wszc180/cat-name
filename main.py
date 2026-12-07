#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That — one line.

Writes a single line of plain text (the cat's name and why it is called
that) to /output/entry.txt, and mirrors it into entry.txt in the repo.
"""

import os
import stat

LINE = "My cat is called Password because I found him asleep on my keyboard, and nine years later he is still impossible to change."


def main() -> None:
    line = LINE

    # Sealed gate: one line, 1-280 chars, not only whitespace, no
    # leading/trailing whitespace.
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert line.strip() == line, "entry must not have leading/trailing whitespace"
    assert line.strip(), "entry must not be only whitespace"

    print(line)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)

    try:
        repo_entry = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(repo_entry, "w", encoding="utf-8") as f:
            f.write(line)
        os.chmod(repo_entry, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
