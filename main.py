"""Roast Sprint entry: writes one sharp one-line roast of a cringey
LinkedIn hustle-culture post to /output/entry.txt.

The roast targets two hustle-culture cliches at once -- "building in
public" and the "personal brand" humblebrag -- and lands the sting in a
single line: the poster did not build anything, they just rebranded
getting fired.
"""

import os

ROAST = "You didn't build in public \u2014 you got fired in public and called it a personal brand."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
