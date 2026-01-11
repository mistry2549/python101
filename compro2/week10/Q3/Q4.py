import csv


header = ["Name","Age","E-mail","Mobile","Sex"]

with open("worker.csv", "r") as f:
    reader = csv.reader(f)
    rows = list(reader)

col_widths = [len(h) for h in header]
for row in rows:
    for i, cell in enumerate(row):
        col_widths[i] = max(col_widths[i], len(cell))

def format_row(row):
    return " ".join(cell.ljust(col_widths[i]) for i, cell in enumerate(row))

print(format_row(header))
for row in rows:
    print(format_row(row))
