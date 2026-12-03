"""make.fun one-liner entry: The Router's Alibi.

Writes a single original line, the excuse a WiFi router gives for
dropping the connection at exactly the wrong moment, to
$MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
"""

import os

LINE = "I overheard your boss say 'you're on mute' and decided to make it true. Consider it a dramatic exit, on me."

assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"
assert "\u2014" not in LINE, "line must not contain an em dash"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
