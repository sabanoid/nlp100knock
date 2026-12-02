filename = "popular-names.txt"

with open(filename, "r", encoding="utf-8") as f:
    names = {line.split("\t")[0] for line in f}

# 種類数
print(len(names))
# アルファベット昇順 A->Z
for name in sorted(names):
    print(name)