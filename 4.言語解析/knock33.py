import spacy
import ginza
import pandas as pd
from knock30 import sentences

nlp = spacy.load("ja_ginza")
# sentence() に対し splitline() で1行ずつ分割
# strip() でインデント（空白）を除去して一つの文字列に繋ぎ直す
text = "".join(line.strip() for line in sentences().splitlines())
# テキストを解析、文・文節・トークン・係り受け情報をすべて持った Doc オブジェクトを生成
doc = nlp(text)

# 1
for sent in doc.sents:
    # 2
    for span in ginza.bunsetu_spans(sent):
        # 3
        head_token = span.root.head
        # 4
        if head_token == span.root:
            continue
        # 5
        head_span = ginza.bunsetu_span(head_token)
        print(f"{span.text}\t{head_span.text}")

# 1, sentence に分割
# 2, bunsetu に分割
# 3, 文節の中心語が係る先のトークン
# 4, 係り先が自分ならスキップ
# 5, head_tokenが含まれる文節全体を取得


# df = []
# pd.set_option("display.unicode.east_asian_width", True)
# df = pd.DataFrame(dependency, columns=["係り", "受け"])
# print(df)