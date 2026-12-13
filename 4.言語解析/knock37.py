import json
from collections import Counter
from pathlib import Path
import pandas as pd
import spacy
from knock36 import text_cleaner

chap3_dir = Path(__file__).resolve().parent.parent / "3.正規表現"
target = chap3_dir / "jawiki-country.json"


def nouns_extractor(text, nlp) -> list[str]:
    nouns = []
    for sentence_line in text.splitlines():
        sentence_line = sentence_line.strip()
        if not sentence_line:
            continue
        doc = nlp.make_doc(sentence_line)
        for token in doc:
            # 名詞（普通名詞 NOUN・固有名詞 PROPN）のみ抽出
            if token.pos_ in ("NOUN", "PROPN"):
                nouns.append(token.text)
    return nouns


if __name__ == "__main__":
    counter = Counter()
    nlp = spacy.load("ja_ginza")

    with open(target, "r", encoding="utf-8") as f:
        for line in f:
            article = json.loads(line)
            cleaned = text_cleaner(article["text"])
            for noun in nouns_extractor(cleaned, nlp):
                counter[noun] += 1

    top20 = counter.most_common(20)

    pd.set_option("display.unicode.east_asian_width", True)
    df = pd.DataFrame(top20, columns=["名詞", "出現頻度"])
    df.index += 1
    print(df)