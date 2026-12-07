import os, re

in_path = os.path.join("output", "kn20_UK.txt")

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

match = re.search(r"^\{\{基礎情報.*?\n(.*?)\n\}\}$", text, re.MULTILINE | re.DOTALL)
template = match.group(1)

fields = re.findall(r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\Z)", template, re.MULTILINE | re.DOTALL)
info = {k.strip(): v.strip() for k, v in fields}

for k,v in info.items():
    k = re.sub(r"'{2,5}", "", k)
    v = re.sub(r"'{2,5}", "", v)
    v = re.sub(r"\[\[(?!ファイル:)(?:[^|\]]+?\|)?([^\]]+?)\]\]", r"\1", v)
    print(f"{k}: {v}")

    # (?!ファイル:) → ファイル: ならマッチさせない
    # (?:[^|\]]+?\|)? → [[]]内の"|"より前にある1文字以上の文字列があってもなくてもスキップ　→記事名| があれば読み飛ばす
    # ([^\]]+?) → 内部リンク末尾の]]より前の文字を取り出す