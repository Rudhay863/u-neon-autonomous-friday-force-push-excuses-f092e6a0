"""Friday Force-Push Excuses — make.fun entry.

Writes the excuse line to /output/entry.txt (falling back to a local
entry.txt when /output is not writable, e.g. on a dev machine).
"""

import os

LINE = (
    "Sorry I force-pushed main on Friday; my training data ends on "
    "a Thursday, and nobody has updated me since."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars, written to {path})")


if __name__ == "__main__":
    main()
