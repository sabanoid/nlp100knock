import os, re

in_path = os.path.join("output", "kn20_UK.txt")

def remove_markup(text):
    # 26で作成した強調マークアップの除去
    text = re.sub(r"'{2,5}", "", text)
    # 27で作成した内部リンクの除去
    text = re.sub(r"\[\[(?!ファイル:)(?:[^|\]]+?\|)?([^\]]+?)\]\]", r"\1", text)
    # <br />のようなHTMLタグを除去
    text = re.sub(r"<.*?>", "", text)
    # 外部リンク[http://...]の除去
    text = re.sub(r"\[https?://.*?\]", "", text)
    # cite webテンプレートの除去
    text = re.sub(r"\{\{Cite web\|.*?\}\}", "", text)
    # 箇条書きの除去 (各行の先頭を見る)
    text = re.sub(r"^\*+", "", text, flags=re.MULTILINE)
    # テンプレート除去　Cite web
    text = re.sub(r"\{\{Cite web\|.*?\}\}", "", text)
    # テンプレート除去　{{0}}, {{en icon}}
    text = re.sub(r"\{\{[^|{}]+\}\}", "", text)
    # 仮リンクテンプレートは第一引数だけ残す
    text = re.sub(r"\{\{仮リンク\|([^|]+)\|.*?\}\}", r"\1", text)
    # 他のテンプレートは最後の | より後ろだけ残す
    text = re.sub(r"\{\{(?:[^|{}]*\|)+([^|{}]*)\}\}", r"\1", text)
    # ファイルのファイル名だけ残す
    text = re.sub(r"\[\[ファイル:([^|\]]+).*?\]\]", r"\1", text)
    return text

if __name__ == "__main__":
    with open(in_path, "r", encoding="utf-8") as f:
        text = f.read()

    match = re.search(r"^\{\{基礎情報.*?\n(.*?)\n\}\}$", text, re.MULTILINE | re.DOTALL)
    template = match.group(1)

    fields = re.findall(r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\Z)", template, re.MULTILINE | re.DOTALL)
    info = {k.strip(): v.strip() for k, v in fields}

    for k,v in info.items():
        k = remove_markup(k)
        v = remove_markup(v)
        print(f"{k}: {v}")

        # (?!ファイル:) → ファイル: ならマッチさせない
        # (?:[^|\]]+?\|)? → [[]]内の"|"より前にある1文字以上の文字列があってもなくてもスキップ　→記事名| があれば読み飛ばす
        # ([^\]]+?) → 内部リンク末尾の]]より前の文字を取り出す