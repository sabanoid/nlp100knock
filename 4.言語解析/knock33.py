import spacy
import ginza
from knock30 import sentences

nlp = spacy.load("ja_ginza")
text = sentences()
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


###############################################
# トークン属性 (token.○○)
# .text     表層形（文章中のそのままの表記）
# .lemma_   原形・基本形（Janome の base_form 相当）
# .pos_	    品詞（Universal Dependencies の大分類）
# .tag_	    詳細な日本語品詞（Sudachi/UniDic 形式）
# .dep_	    係り受け関係ラベル
# .head	    係り先のトークン（Token オブジェクト）
# .children	自分に係ってくるトークン一覧
# .ent_type_	固有表現ラベル（人名・地名など）
# .i	    文書先頭からのトークン番号（0始まり）