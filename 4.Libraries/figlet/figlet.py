import sys
import random

from pyfiglet import Figlet

figlet = Figlet()


def main():
    # コマンドライン引数を解析してフォントを設定します。
    figlet.setFont(font=choose_font())

    # ユーザーからの入力を選択したフォントで出力します。
    text = input("Input: ")
    print(figlet.renderText(text))


def choose_font():
    # 利用可能なフォントのリストを取得します。
    font_list = figlet.getFonts()

    # コマンドライン引数が１つだけの場合、フォントをランダムに選択して返します。
    if len(sys.argv) == 1:
        return random.choice(font_list)

    # コマンドライン引数が３つで、かつ指定されたフォントがfont_listに含まれていれば、そのフォントを返します。
    elif (
        len(sys.argv) == 3
        and (sys.argv[1] in ("-f", "--font"))
        and sys.argv[2] in font_list
    ):
        return sys.argv[2]

    # それ以外の場合は、エラーを出力して終了します。
    else:
        sys.exit("Invalid usage")


if __name__ == "__main__":
    main()
