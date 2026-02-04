def main():
    n = 50
    while n > 0:
        print(f"Amount due: {n}")
        coin = int(input("Insert Coin: "))
        n -= coin if coin in (25, 10, 5) else 0

    print(f"Change Owed: {abs(n)}")  # abs() gives the absolute value (how far from 0)


if __name__ == "__main__":
    main()
