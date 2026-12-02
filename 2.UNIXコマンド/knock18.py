from collections import Counter

filename = "popular-names.txt"

with open(filename, "r", encoding="utf-8") as f:
    freq_names = Counter(line.split("\t")[0] for line in f)

for name, count in freq_names.most_common():
    print(f"{name}\t{count}")