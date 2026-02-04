def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):

    # Ensure length between 2 and 6 characters
    if not 2 <= len(s) <= 6:
        return False

    # Ensure only alphanumeric characters
    if not s.isalnum():
        return False

    # Ensure plate begins with at least 2 letters
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    # Iterate over each character
    for i in range(len(s)):

        # Ensure first number isn't 0
        if i > 0 and s[i].isdigit() and s[i - 1].isalpha() and s[i] == "0":
            return False

        # Ensure plate doesn't switch from numbers back to letters
        if i > 0 and s[i].isalpha() and s[i - 1].isdigit():
            return False

    # If we got this far
    return True


if __name__ == "__main__":
    main()
