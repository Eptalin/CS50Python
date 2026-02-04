def main():

    # 月の名前を順番に並べたリストを初期化します。
    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]

    # whileループを使って、ユーザーの入力を受け取ります。
    while True:
        in_date = input("Date: ").strip()

        # 入力を処理します。
        try:
            # 　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　 ぶんかつ　　　　　 しゅとく
            # もし入力にスラッシュが含まれていれば、「月／日／年」の形として、分割して月・日・年を取得します。
            if "/" in in_date:
                mm, dd, yyyy = map(int, in_date.split("/"))

            # もし入力にコンマが含まれていれば、「月　日, 年」の形として、分割して月・日・年を取得します。
            # 月は文字の形式なので、monthsリストを使って数字に変換します。
            elif "," in in_date:
                mm, dd, yyyy = in_date.split()
                yyyy = int(yyyy)
                mm = months.index(mm.title()) + 1
                dd = int(dd.replace(",", ""))

            # それ以外なら、無効な形式としてエラーを出します。
            else:
                raise ValueError

            # もし日・年・月のどれかが正しい範囲に入っていなければ、エラーを出します。
            if not (0 <= dd <= 31) or not (0 <= mm <= 12) or not (0 <= yyyy <= 9999):
                raise ValueError

            # 入力が正しく取得できたら、ループを抜けます。
            break

        # もし入力が間違っていたら、無視してもう一度入力を求めます。
        except ValueError:
            pass

    # 最後に年は４桁、月と日は２桁で整えて表示します。
    print(f"{yyyy:04}-{mm:02}-{dd:02}")


if __name__ == "__main__":
    main()