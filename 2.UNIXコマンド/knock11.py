filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as f:
    for _, line in zip(range(N), f):
        print(line, end="")



from itertools import islice

filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as f:
    for line in islice(f, N):
        print(line, end="")