def main():

    n = int(input("N: "))

    for s in sheep(n):
        print(s)


def sheep(n):
    for i in range(n):
        # 'yield' is like return, but returns little pieces at a time, 
        # rather than waiting for the full for loop to end first.
        # Allows us to store less data in memory even when returning a million sheep or so.
        yield "🐑" * (i + 1)


if __name__ == "__main__":
    main()
