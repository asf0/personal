from urllib.request import urlopen
from html.parser import HTMLParser

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_td = False
        self.current_cell = []
        self.cells = []

    def handle_starttag(self, tag, attrs):
        if tag == "td":
            self.in_td = True
            self.current_cell = []

    def handle_endtag(self, tag):
        if tag == "td" and self.in_td:
            text = "".join(self.current_cell).strip()
            self.cells.append(text)
            self.in_td = False

    def handle_data(self, data):
        if self.in_td:
            self.current_cell.append(data)


def secret_message(doc_url: str) -> None:
    with urlopen(doc_url) as response:
        html = response.read().decode("utf-8", errors="replace")

    parser = TableParser()
    parser.feed(html)
    cells = parser.cells

    points = []
    for i in range(0, len(cells) - 2, 3):
        x_text = cells[i]
        ch = cells[i + 1]
        y_text = cells[i + 2]

        if not x_text.isdigit() or not y_text.isdigit():
            continue

        x = int(x_text)
        y = int(y_text)
        points.append((x, y, ch))

    if not points:
        print("No valid character data found.")
        return

    max_x = max(x for x, _, _ in points)
    max_y = max(y for _, y, _ in points)
    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    for x, y, ch in points:
        grid[y][x] = ch

    for y in range(max_y, -1, -1):
        print("".join(grid[y]))

secret_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")