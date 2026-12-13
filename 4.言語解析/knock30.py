from janome.tokenizer import Tokenizer
import pandas as pd


def sentences() -> str:
    text = """
    メロスは激怒した。
    必ず、かの邪智暴虐の王を除かなければならぬと決意した。
    メロスには政治がわからぬ。
    メロスは、村の牧人である。
    笛を吹き、羊と遊んで暮して来た。
    けれども邪悪に対しては、人一倍に敏感であった。
    """
        
    # text に対し splitline() で1行ずつ分割
    # strip() でインデント（空白）を除去して一つの文字列に繋ぎ直す
    clean_text = "".join(line.strip() for line in text.splitlines())
    
    return clean_text

# t.surface 表層形（文章中のそのままの表記）
# t.part_of_speech 品詞（大分類～再分類のカンマ区切り）
# t.infl_type 活用型
# t.infl_form 活用形
# t.base_form 原形（基本形）
# t.reading 読み
# t.phonetic 発音

if __name__ == "__main__":
    t = Tokenizer()
    text = sentences()
    verbs = []

    for token in t.tokenize(text):
        pos = token.part_of_speech.split(',')[0]
        if pos == '動詞':
            # token.surface で文章中の表記
            # token.base_from は原型
            verbs.append(token.surface)

    df = []
    # 全角文字でも列の見た目がずれないようにpandasの表示設定を変更
    pd.set_option("display.unicode.east_asian_width", True)
    # verbs を DataFrameに変換、verbs内のタプルの要素列に見出しを作成
    df = pd.DataFrame(verbs, columns=["文章中"])
    print(df)