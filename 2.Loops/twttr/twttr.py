def main():

    # Prompt user for input
    text = input("Input: ")

    # ---- CS50 Python Basic Method ----

    print("Output: ", end="")
    for c in text:
        # in ('aeiou') checks substrings, so don't need to separate characters out.
        if c in ("aeiouAEIOU"):
            c = ""
        print(c, end="")
    print()

    # ---- Alternative Method ----

    txt = "".join(c for c in text if c not in ("aeiouAEIOU"))
    print(f"Output: {txt}")

    # ---- Super Succinct Method ----
    
    print(f"Output: {"".join(c for c in text if c not in ("aeiouAEIOU"))}")

    # NOTE: For Alternative and Succinct methods, can use input() in lieu of text variable.


if __name__ == "__main__":
    main()
