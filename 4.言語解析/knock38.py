import json
import math
from collections import Counter

import pandas as pd
import spacy
from knock36 import text_cleaner
from knock37 import nouns_extractor, target

nlp = spacy.load("ja_ginza")

doc_count = 0             # 全記事数 N
df_counter = Counter()    # 各名詞が何記事に出現したか (DF)
japan_nouns = Counter()   # 記事「日本」における名詞の出現回数

with open(target, "r", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        cleaned = text_cleaner(article["text"])
        nouns = nouns_extractor(cleaned, nlp)

        doc_count += 1
        # set(nouns) で記事内の重複を除いてから加算 -> 出現した記事数(DF)になる
        df_counter.update(set(nouns))

        if article["title"] == "日本":
            japan_nouns.update(nouns)

# 記事「日本」の全名詞数
total_japan_nouns = sum(japan_nouns.values())

# TF, IDF, TF-IDF を計算
scores = []
for word, count in japan_nouns.items():
    tf = count / total_japan_nouns
    idf = math.log(doc_count / df_counter[word]) + 1
    tfidf = tf * idf
    scores.append((word, tf, idf, tfidf))

# TF-IDF の降順でソートして上位20語を取得
scores.sort(key=lambda x: x[3], reverse=True)
top20 = scores[:20]

pd.set_option("display.unicode.east_asian_width", True)
df = pd.DataFrame(top20, columns=["名詞", "TF", "IDF", "TF-IDF"])
df.index += 1
print(df)