import json, os
from collections import Counter
import matplotlib.pyplot as plt
import spacy
from knock36 import target, text_cleaner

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
                if token.is_space or token.is_punct or token.pos_ == "SYM":
                    continue
                counter[token.text] += 1

# 出現頻度の降順に並べたリストと順位（1始まり）を作成
freqs = [count for _, count in counter.most_common()]
ranks = range(1, len(freqs) + 1)

# 両対数グラフをプロット
plt.rcParams["font.family"] = "Meiryo"
plt.figure(figsize=(8, 6))
plt.loglog(ranks, freqs, marker="o", linestyle="none", markersize=2)
plt.xlabel("出現順位：Rank (log)")
plt.ylabel("出現頻度：Frequency (log)")
plt.title("Zipfの法則 (jawiki-country)")
plt.grid(True, which="both", linestyle="--", alpha=0.5)

out_path = os.path.join("output", "kn39.png")
plt.savefig(out_path, dpi=150, bbox_inches="tight")


# Zipf（ジップ）の法則:
# 自然言語のコーパスにおいて、単語の出現頻度 f は出現頻度順位 r に反比例する（f ∝ 1 / r）という経験則。
# 例: 2位の単語は1位の約1/2回、10位の単語は約1/10回、100位の単語は約1/100回しか出現しない。
# 両辺の対数を取ると log(f) = -log(r) + 定数 となるため、
# 横軸を順位・縦軸を出現頻度にした両対数グラフでプロットする