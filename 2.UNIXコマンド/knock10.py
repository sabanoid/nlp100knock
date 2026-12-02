filename = "popular-names.txt"

with open(filename, "r", encoding="utf-8") as f:
    line_count = sum(1 for _ in f)

print(line_count)