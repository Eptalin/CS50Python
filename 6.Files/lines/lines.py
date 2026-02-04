import sys


def main():
    # 　　　　　　　　　　　 かくちょうし　 けんしょう
    # コマンドライン引数の数と .py 拡張子を検証します
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    # 有効なコードの行数を出力します
    print(count_lines(sys.argv[1]))


def count_lines(filename):
    # ファイルが存在すれば、処理を始める
    try:
        with open(filename) as f:
            lines = 0
            # 　　　　　　　　　　　　　　　くうぎょう
            # 実際のコード部分だけ数えます（空行やコメントを無視します）
            for line in f:
                stripped = line.strip()
                if stripped and not stripped.startswith("#"):
                    lines += 1
        # 行数を返します
        return lines

    # 　　　　　　　　　　　　　　　　　　　　　　　　ほそく(capture)
    # ファイルが存在しない場合、FileNotFoundError を捕捉して終了します
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
