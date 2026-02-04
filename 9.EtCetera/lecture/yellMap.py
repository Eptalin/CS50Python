def main():
    yell("this", "is", "cs50", "python")


def yell(*words):
    upper = map(str.upper, words)
    print(*upper)


if __name__ == "__main__":
    main()
