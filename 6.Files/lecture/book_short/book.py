def main():
    # Open alice.txt and read it line-by-line
    with open("alice.txt") as f:
        contents = f.readlines()

    # Open (or create) chapter1.txt and write to it line-by-line
    with open("chapter1.txt", "w") as f:
        f.writelines(contents[52:271])


if __name__ == "__main__":
    main()