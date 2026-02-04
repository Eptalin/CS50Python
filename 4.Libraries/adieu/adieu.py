import inflect

p = inflect.engine()


def main():
    # 名前を保存するためのリストを初期化します。
    names = []

    # ユーザーからの入力を繰り返し受け取り、names に追加していきます。
    while True:
        try:
            names.append(input("Name: ").title())
        # ユーザーが Ctrl+D または Ctrl+C を押した場合、ループを終了します。
        except (EOFError, KeyboardInterrupt):
            print()
            break

    # 入力された名前を含むメッセージを出力します。
    print(f"Adieu, adieu, to {p.join(names, conj='and')}")


if __name__ == "__main__":
    main()
