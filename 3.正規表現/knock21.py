import re, os

in_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

categories = re.findall(r"^\[\[Category:.*\]\]$", text, re.MULTILINE)
for line in categories:
    print(line)