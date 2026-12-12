from knock30 import sentences
from janome.tokenizer import Tokenizer

t = Tokenizer()
text = sentences()

# t.tokenize(text) でトークンを1つずつ順番に取り出し、list(...) でリストに変換
tokens = list(t.tokenize(text))

# tri-gram tukuru
for t1, t2, t3 in zip(tokens, tokens[1:], tokens[2:]):
    if(
        t1.part_of_speech.startswith("名詞,")
        and t2.surface == "の"
        and t3.part_of_speech.startswith("名詞,")
    ):
        print(t1.surface + t2.surface + t3.surface)