import os, re

in_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

match = re.search(r"^\{\{基礎情報.*?\n(.*?)\n\}\}$", text, re.MULTILINE | re.DOTALL)
template = match.group(1)

fields = re.findall(r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\Z)", template, re.MULTILINE | re.DOTALL)
info = {k.strip(): v.strip() for k, v in fields}

print(info)
print("---------------------------------------")
for k,v in info.items():
    print(f"{k}: {v}")