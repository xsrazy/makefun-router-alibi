"""make.fun one-liner entry for the bounty "The Router's Alibi".

The brief asks for the excuse a WiFi router would give for dropping
the connection at exactly the wrong moment. The angle used here is
a router with a mischievous streak: it overheard the boss say
"you're on mute" on a video call and decided to make that literally
true by cutting the connection, then frames the sabotage as a
dramatic exit performed as a favour.

Output contract, enforced by the code below:
  - exactly one line, 1 to 140 characters long
  - written as raw UTF-8 bytes to $MAKEFUN_OUTPUT_DIR/entry.txt
  - no trailing newline, so the file is exactly 107 bytes
  - no em dash anywhere in the line

The line itself is a module constant so the entry text is easy to
audit: read LINE and you have read the whole submission.
"""

import os

LINE = "I overheard your boss say 'you're on mute' and decided to make it true. Consider it a dramatic exit, on me."

assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert "\u2014" not in LINE, "line must not contain an em dash"


def write_entry(path, line):
    """Write one line to path as UTF-8 bytes, no trailing newline.

    Returns the number of bytes written.
    """
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    return len(data)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    nbytes = write_entry(path, LINE)
    with open(path, "rb") as f:
        assert f.read() == LINE.encode("utf-8"), "entry.txt mismatch"
    print("wrote %d bytes to %s" % (nbytes, path))


if __name__ == "__main__":
    main()
