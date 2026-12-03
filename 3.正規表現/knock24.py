import re, os

in_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

# (?:~~) で抽出しない対象を指定
# .+? 改行を除いた任意の文字を1回以上繰り返す最短の範囲
mediafiles = re.findall(r"(?:ファイル|File):(.+?)(?:\||\]\]|\n)", text, re.MULTILINE)
for mediafile in mediafiles:
    print(f"{mediafile}", end="\n")