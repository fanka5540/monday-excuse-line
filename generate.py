"""Entry for the make.fun contest "The Monday Excuse Line".

Writes the one-line excuse to /output/entry.txt when run.
"""

import os

LINE = "My alarm clock and I are in a trial separation."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
