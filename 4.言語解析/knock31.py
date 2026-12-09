from knock30 import sentences
from janome.tokenizer import Tokenizer
import pandas as pd

t = Tokenizer()

text = sentences()
verbs = []

for token in t.tokenize(text):
    pos = token.part_of_speech.split(',')[0]
    if pos == '動詞':
        # token.surface で文章中の表記
        # token.base_from は原型
        verbs.append((token.surface, token.base_form))

df = []
# 全角文字でも列の見た目がずれないようにpandasの表示設定を変更
pd.set_option("display.unicode.east_asian_width", True)
# verbs を DataFrameに変換、verbs内のタプルの要素列に見出しを作成
df = pd.DataFrame(verbs, columns=["文章中", "原形"])
print(df)