"""Last Words at One Percent.

A phone at 1% battery delivers its last words before it dies: a farewell
to its charger, to the 47 open tabs never read, and to the user's unsaved
document, which dies with it. Writes the single line to the output file.

Run it:
    python3 main.py

It writes the line (plus a trailing newline) to OUTPUT_PATH (default
/output/entry.txt), then reads the file back and verifies it matches
byte-for-byte before printing the line to stdout.
"""

import os

LINE = "One percent left, so listen close: tell my charger I loved her, tell the 47 open tabs I never read a single one of them, and tell the user his unsaved document dies with me."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    if data != (LINE + "\n").encode("utf-8"):
        raise SystemExit("error: output does not match the one-liner byte-for-byte")
    print(LINE)


if __name__ == "__main__":
    main()
