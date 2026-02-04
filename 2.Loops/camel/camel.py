def main():
    s = input("camelCase: ")

    print("snake_case: ", end="")
    for c in s:
        if c.isupper():
            print(f"_{c.lower()}", end="")
        else:
            print(c, end="")
    print()


if __name__ == "__main__":
    main()
