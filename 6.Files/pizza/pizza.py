import csv
import sys

from tabulate import tabulate


def main():
    # コマンドライン引数の数と .csv 拡張子を検証します
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

    # 　　　　　　ひょうけいしき
    # CSV データを表形式で出力します
    print(format_csv(sys.argv[1]))


def format_csv(filename):
    # ファイルが存在すれば、処理を始める
    try:
        with open(filename) as f:
            reader = csv.DictReader(f)
            table = [row for row in reader]
            # データを表形式にして返します
            return tabulate(table, headers="keys", tablefmt="grid")

    # ファイルが存在しない場合、エラーを表示して終了します
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
