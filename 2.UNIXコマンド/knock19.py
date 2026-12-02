import os

filename = "popular-names.txt"
out_dir = "output"
out_path = os.path.join(out_dir, "kn19.md")

with open(filename, "r", encoding="utf-8") as f:
    pairs = [(int(line.split("\t")[2]), line) for line in f]

pairs.sort(reverse=True)

with open(out_path, "w", encoding="utf-8") as out:
    for _, line in pairs:
        out.writelines(line)