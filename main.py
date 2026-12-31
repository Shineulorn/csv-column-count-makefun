"""CSV column count: count fields per line, honoring quoted commas."""

import os
import re

TOKEN = re.compile(r'""|"|,')


def field_count(line: str) -> int:
    if '"' not in line:
        return line.count(",") + 1
    count = 1
    in_quotes = False
    for match in TOKEN.finditer(line):
        token = match.group()
        if token == '""' and in_quotes:
            continue  # escaped quote inside a quoted section
        if token == '"':
            in_quotes = not in_quotes
        elif token == "," and not in_quotes:  # field separator
            count += 1
    return count


def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, encoding="utf-8") as fh:
        text = fh.read()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    out = "".join(f"{field_count(line)}\n" for line in lines)
    with open("/output/" + name.removesuffix(".in") + ".out", "w", encoding="utf-8") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
