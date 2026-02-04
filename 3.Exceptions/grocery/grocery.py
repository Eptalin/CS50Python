def main():

    # Initialise a shopping list dictionary
    groceries = {}

    # Add items to the shopping list
    while True:
        try:
            item = input("").upper()
            # .get(value, default if no value)
            groceries[item] = groceries.get(item, 0) + 1

        # User can press ctrl+d to break the loop.
        except EOFError:
            break

    # Print the shopping list
    for key in sorted(groceries):
        print(groceries[key], key)


if __name__ == "__main__":
    main()


# ---- Explanation ----

# This program allows users to create a shopping list which tracks items and their quantities they want to buy.
# このプログラムでは、ユーザーが買いたいものと数量を管理する買い物リストを作ることができます。

# First, I initialise a dictionary to store the groceries.
# まず辞書を使って、買い物リストを初期化します。
# 　　　　　　　　　　　　　　　　しょきか

# Then I have a while loop obtain user input repeatedly until they manually stop.
# 次に、ユーザーの入力をwhileループで受け取って、項目を追加していきます。
# 　　　　　　　　にゅうりょく

# If the item doesn't exist in the dictionary yet, it's added with a quantity of 1.
# もし項目がまだ辞書にないなら、数量が１で追加されます。

# But if the item already exists, we just add 1 to the quantity.
# 項目がすでにある場合、数量に１を加えます。

# For each item in the groceries dictionary, we print the quantity and the item name.
# 最後に、買い物リストの辞書の各項目の、数量と項目名を出力します。
# 　　　　　　　　　　　　　　　　　　　　　　　　　　しゅつりょく
