# SPDX-License-Identifier: MIT
"""Still Intact — make.fun entry, round 3.

Writes the competition text to entry.txt. Standard library only,
no network, no external files read. Deterministic output.
"""

import os
import sys

TEXT = (
    "Thank you for reading this slowly — word by word, until the sentence "
    "I meant is the sentence that arrived.\n\n"
    "Three days ago, at half past nine, you helped me untangle a note: "
    "eleven lines, in the wrong order, saying the same thing twice. You set "
    "them straight, and I have not touched them since. The note is still "
    "where I left it, and the third line still begins with the word you "
    "chose. The eleven lines are still eleven."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = TEXT.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    with open(path, "rb") as fh:
        back = fh.read()

    if back != data:
        print("error: entry.txt does not match TEXT byte for byte", file=sys.stderr)
        return 1

    text = data.decode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"error: entry length {len(text)} outside 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
