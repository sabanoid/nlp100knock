import json
import re
from collections import Counter
from pathlib import Path
import pandas as pd
import spacy

chap3_dir = Path(__file__).resolve().parent.parent / "3.正規表現"
target = chap3_dir / "jawiki-country.json"


def text_cleaner(text) -> str:
    # HTMLコメント・<ref>タグ（中身ごと）・その他HTMLタグを除去
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", "", text)

    # 表組 {| ... |} を除去
    text = re.sub(r"\{\|.*?\|\}", "", text, flags=re.DOTALL)

    # テンプレート {{ ... }} を内側から繰り返し除去（入れ子にも対応）
    while True:
        new_text = re.sub(r"\{\{[^{}]*\}\}", "", text)
        if new_text == text:
            break
        text = new_text

    # ファイル・カテゴリリンクを除去
    text = re.sub(r"\[\[(?:ファイル|File|Category|カテゴリ):[^\]]+\]\]", "", text)

    # 強調マークアップ（''〜'''''）を除去
    text = re.sub(r"'{2,5}", "", text)

    # 内部リンク [[記事名|表示名]] -> 表示名、[[記事名]] -> 記事名
    text = re.sub(r"\[\[(?:[^|\]]+\|)?([^\]]+)\]\]", r"\1", text)

    # 外部リンク [https://... 表示名] -> 表示名、[https://...] -> ""
    text = re.sub(r"\[https?://[^\s\]]+(?:\s+([^\]]+))?\]", r"\1", text)

    # 見出し == 見出し == -> 見出し
    text = re.sub(r"^=+\s*(.*?)\s*=+$", r"\1", text, flags=re.MULTILINE)

    # 箇条書きなどの行頭記号を除去
    text = re.sub(r"^[*#;:]+\s*", "", text, flags=re.MULTILINE)

    return text


if __name__ == "__main__":
    nlp = spacy.load("ja_ginza")
    counter = Counter()

    with open(target, "r", encoding="utf-8") as f:
        for line in f:
            article = json.loads(line)
            cleaned = text_cleaner(article["text"])

            for sentence_line in cleaned.splitlines():
                sentence_line = sentence_line.strip()
                if not sentence_line:
                    continue
                doc = nlp.make_doc(sentence_line)
                for token in doc:
                    # 空白・改行・句読点・記号(SYM)を除外
                    if token.is_space or token.is_punct or token.pos_ == "SYM":
                        continue
                    counter[token.text] += 1

    top20 = counter.most_common(20)

    pd.set_option("display.unicode.east_asian_width", True)
    df = pd.DataFrame(top20, columns=["単語", "出現頻度"])
    df.index += 1
    print(df)