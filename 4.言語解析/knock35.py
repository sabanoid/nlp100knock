import spacy

nlp = spacy.load("ja_ginza")
text = "メロスは激怒した。"
doc = nlp(text)

DEP_JA = {
    "ROOT": "述語",
    "nsubj": "主語",
    "obj": "目的語",
    "obl": "斜格語",
    "nmod": "名詞修飾",
    "amod": "形容詞修飾",
    "advmod": "副詞修飾",
    "acl": "連体修飾節",
    "advcl": "連用修飾節",
    "case": "格助詞",
    "aux": "助動詞",
    "cop": "断定",
    "mark": "接続助詞",
    "cc": "接続詞",
    "conj": "並列",
    "punct": "句読点",
}

def dep_2_Jp(dep) -> str:
    dep_jpnize = DEP_JA.get(dep)
    return dep_jpnize

def print_tree(token, level):
    indent = "  " * level + ("└─ " if level > 0 else "")
    print(f"{indent}{token.text} ({dep_2_Jp(token.dep_)})")
    # token.children でこの単語にかかってくる子トークン
    for child in token.children:
        print_tree(child, level + 1)

for sent in doc.sents:
    print_tree(sent.root, level=0)