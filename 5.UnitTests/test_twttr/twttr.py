def main():

    # Prompt user for input
    text = input("Input: ")
    print(f"Output: {shorten(text)}")


def shorten(word):
    # Return word with vowels removed
    return "".join(c for c in word if c.lower() not in ("aeiou"))


if __name__ == "__main__":
    main()
