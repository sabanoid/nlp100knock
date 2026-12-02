import random, os

filename = "popular-names.txt"
out_dir = "output"

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

random.shuffle(lines)
out_path = os.path.join(out_dir, "kn16.md")
with open(out_path, "w", encoding="utf-8") as out:
    out.writelines(lines)