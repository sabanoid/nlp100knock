from collections import deque

filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as f:
    for line in deque(f, maxlen=N):
        print(line, end="")