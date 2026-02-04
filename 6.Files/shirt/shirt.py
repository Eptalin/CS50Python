import os
import sys

from PIL import Image, ImageOps
from tabulate import tabulate


def main():
    # コマンドライン引数の数を検証します
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    ext1 = os.path.splitext(sys.argv[1])[1]
    ext2 = os.path.splitext(sys.argv[2])[1]

    # 入力ファイルの拡張子が有効か確認します
    if ext1.lower() not in (".jpg", ".jpeg", ".png"):
        sys.exit("Invalid image files")
    # 入力ファイルと出力ファイルの拡張子が一致することを確認します
    if ext1 != ext2:
        sys.exit("Input and output have different extensions")

    try:
        # 入力ファイルをリサイズし、シャツ画像を重ねて、出力ファイルの名で保存します
        with Image.open(sys.argv[1]) as img, Image.open("shirt.png") as shirt:
            img = ImageOps.fit(img, shirt.size)
            img.paste(shirt, shirt)
            img.save(sys.argv[2])

    # 入力ファイルが見つからない場合はエラーを表示して終了します
    except:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    main()
