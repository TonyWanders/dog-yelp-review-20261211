"""Dog Yelp review entry for make.fun.

Writes one Yelp-style line, at most 199 characters, reviewing life
with the owner from the dog's point of view. The text is fixed, so
every run produces exactly the same bytes.
"""

import os
import sys

ENTRY = (
    "4 stars: he apologizes to the Roomba every time he bumps it, "
    "then steps over me like furniture. Would return nightly anyway: "
    "his feet are warm, and unlike the Roomba, I forgive him."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path):
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 199 characters")
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("-h", "--help"):
        sys.stdout.write("usage: main.py [OUTPUT_PATH]\n")
        return
    target = args[0] if args else os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    write_entry(target)


if __name__ == "__main__":
    main()
