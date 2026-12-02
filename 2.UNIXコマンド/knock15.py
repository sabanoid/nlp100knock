import math, os

filename = "popular-names.txt"
N = 10
out_dir = "output/kn15"
os.makedirs(out_dir, exist_ok=True)

with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()

chunk_size = math.ceil(len(lines) / N)

for i in range(N):
    chunk = lines[i * chunk_size : (i + 1) * chunk_size]
    out_path = os.path.join(out_dir, f"split_{i + 1}.txt")
    with open(out_path, "w", encoding="utf-8") as out:
        out.writelines(chunk)