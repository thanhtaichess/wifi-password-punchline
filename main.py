"""Wi-Fi Password Punchline Sprint — entry writer.

Writes the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only, deterministic, no network.
"""

import os

LINE = (
    "Nobody will reset the router: the password is written "
    "on the back \u2014 of the old router."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
