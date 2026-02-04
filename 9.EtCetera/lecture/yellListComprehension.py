def main():
    yell("this", "is", "cs50", "python")


def yell(*words):
    upper = [word.upper() for word in words]
    print(*upper)


if __name__ == "__main__":
    main()