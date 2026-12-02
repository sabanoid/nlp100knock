import os

CHAPTERS = {
    1: "準備運動",
    2: "UNIXコマンド",
    3: "正規表現",
    4: "言語解析",
    5: "大規模言語モデル",
    6: "単語ベクトル",
    7: "機械学習",
    8: "ニューラルネット",
    9: "事前学習済み言語モデル(BERT型)",
    10: "事前学習済み言語モデル(GPT型)",
}


def create_files(chapter_num, num_1, num_2):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    chapter_dir = os.path.join(base_dir, f"{chapter_num}.{CHAPTERS[chapter_num]}")
    output_dir = os.path.join(chapter_dir, "output")

    os.makedirs(output_dir, exist_ok=True)

    created = 0
    skipped = 0

    for num in range(num_1, num_2 + 1):
        py_path = os.path.join(chapter_dir, f"knock{num:02d}.py")
        md_path = os.path.join(output_dir, f"kn{num:02d}.md")

        for path in (py_path, md_path):
            if os.path.exists(path):
                skipped += 1
            else:
                with open(path, "w", encoding="utf-8"):
                    pass
                created += 1

    print(f"対象ディレクトリ: {chapter_dir}")
    print(f"作成: {created}件 / スキップ(既存): {skipped}件")


def main():
    for k, v in CHAPTERS.items():
        print(f"  {k:2d}: {v}")

    chapter_num = int(input("\n章番号を入力してください (1-10): "))
    
    default_start = (chapter_num - 1) * 10
    default_end = default_start + 9

    num_1_input = input(f"開始番号 num_1 を入力してください [デフォルト: {default_start:02d}]: ").strip()
    num_2_input = input(f"終了番号 num_2 を入力してください [デフォルト: {default_end:02d}]: ").strip()

    num_1 = int(num_1_input) if num_1_input else default_start
    num_2 = int(num_2_input) if num_2_input else default_end

    create_files(chapter_num, num_1, num_2)


if __name__ == "__main__":
    main()