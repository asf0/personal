import re
import sys
import requests
from html.parser import HTMLParser
from pathlib import Path

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self._row = None
        self._cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self._row = []
        elif tag in ("td", "th"):
            self._cell = []
        elif tag == "br" and self._cell is not None:
            self._cell.append(" ")

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self._cell is not None:
            self._row.append("".join(self._cell).strip())
            self._cell = None
        elif tag == "tr" and self._row:
            self.rows.append(self._row)
            self._row = None

def cell_records(rows):
    records = []
    for row in rows:
        if len(row) < 3:
            continue
        x = re.fullmatch(r"\d+", row[0])
        y = re.fullmatch(r"\d+", row[-1])
        if x and y and row[1]:
            records.append((int(x.group()), int(y.group()), row[1][0]))
    return records

def grid(records):
    width = max(x for x, _, _ in records) + 1
    height = max(y for _, y, _ in records) + 1
    rows = [[" "] * width for _ in range(height)]
    for x, y, glyph in records:
        rows[height - 1 - y][x] = glyph          # y grows upward
    return ["".join(row).rstrip() for row in rows]

def print_grid(source):
    local = Path(source)
    if local.is_file():
        document = local.read_text(encoding="utf-8")
    else:
        url = re.sub(r"/(edit|pub|view)([?#].*)?$", "/pub", source)
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        document = response.text
    parser = TableParser()
    parser.feed(document)
    records = cell_records(parser.rows)
    if not records:
        sys.exit("No character rows were found in that document.")
    print("\n".join(grid(records)))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"usage: {sys.argv[0]} <google-doc-url>")
    print_grid(sys.argv[1])