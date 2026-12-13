import spacy
import ginza
from knock30 import sentences

nlp = spacy.load("ja_ginza")
text = sentences()
doc = nlp(text)

for token in doc:
    if token.text == "メロス" and token.dep_ == "nsubj":
        pred = ginza.bunsetu_span(token.head)
        print(pred)



# .dep_ に出てくるラベル
# ROOT	    文の中心（メインの述語）
# nsubj	    主語（名詞主語）
# obj	    目的語（〜を）
# obl	    斜格語（〜に、〜で、〜と など）
# nmod	    名詞を修飾する名詞（〜の）
# amod / acl	    名詞を修飾する形容詞 / 節
# advmod / advcl	動詞などを修飾する副詞 / 節
# case	    格助詞（は・が・を・に・の など）
# aux	    助動詞
# punct	    句読点・記号