def main():
    print(f"${value(input("Greeting: "))}")


def value(greeting):
    txt = greeting.strip().lower()
    if txt.startswith("hello"):
        return 0
    elif txt.startswith("h"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
