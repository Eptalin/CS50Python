import re


def main():
    # 入力が有効なIPv4アドレスかどうか出力します
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    # IPv4 アドレスの形式を判定する正規表現を用意します
    pattern = r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$"

    # マッチしなければ、False を返します
    if not (matches := re.search(pattern, ip)):
        return False

    # 各オクテットをチェックします
    for i in range(4):
        octet = matches.group(i + 1)

        # 0~255範囲外、または先頭に不要な0があれば、False を返します
        if (len(octet) > 1 and octet.startswith("0")) or int(octet) > 255:
            return False

    # すべての条件をクリアしたら、True を返します
    return True


if __name__ == "__main__":
    main()
