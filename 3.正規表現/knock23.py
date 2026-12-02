import re, os

in_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

sections = re.findall(r"^(=.*=)$", text, re.MULTILINE)
for section in sections:
    lev = section.count("=") // 2 - 1
    section = re.sub(r"[^a-zA-Z0-9ぁ-んァ-ヶー一-龥]", "", section)
    print(f"{section} \t Level {lev}", end="\n")