import csv
import sys

from tabulate import tabulate


def main():
    # 入力ファイルと出力ファイルの指定を検証します
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    elif not (sys.argv[1].endswith(".csv") and sys.argv[2].endswith(".csv")):
        sys.exit("Not CSV files")

    format_csv(sys.argv[1], sys.argv[2])


def format_csv(in_filename, out_filename):
    # ファイルが存在すれば、ファイルを開いて処理を行います
    try:
        with open(in_filename) as infile, open(out_filename, "w") as outfile:
            reader = csv.DictReader(infile)
            writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
            writer.writeheader()

            for row in reader:
                # 名前を性と名に分け、新しいファイルに書き込みます
                last, first = row["name"].split(",")
                writer.writerow(
                    {"first": first.strip(), "last": last, "house": row["house"]}
                )

    # ファイルが見つからない場合は、エラーを表示して終了します
    except FileNotFoundError:
        sys.exit(f"Could not read {in_filename}")


if __name__ == "__main__":
    main()
