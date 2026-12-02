"""Last Words at One Percent.

The last words of a phone battery at 1% before the screen goes black:
three farewells — to the charger it loved, to the 47 open tabs it never
read, and to the user's unsaved document, which dies with it.

Running ``python3 main.py`` writes the entry line to ``/output/entry.txt``
(overridable with the ``OUTPUT_PATH`` environment variable) and prints the
same line to stdout. After writing, the program reads the
file back and verifies it matches the entry line exactly, exiting with a
non-zero status if the check fails, so a bad or truncated write can never
pass silently.
"""

import os
import sys

LINE = "One percent left, so listen close: tell my charger I loved her, tell the 47 open tabs I never read a single one of them, and tell the user his unsaved document dies with me."
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as entry_file:
        written = entry_file.read()
    if written != LINE + "\n":
        print("error: output does not match the entry line", file=sys.stderr)
        raise SystemExit(1)
    print(LINE)


if __name__ == "__main__":
    main()
