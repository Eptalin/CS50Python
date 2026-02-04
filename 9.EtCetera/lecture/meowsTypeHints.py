def main():
    number: int = int(input("Number: "))
    meow(number)


# (n: int) is a type hint telling the programmer we expect an int
# (-> None) is a type hint for the return value of the function
# Python does not enforce type hints.
def meow(n: int) -> None:
    for _ in range(n):
        print("meow")


if __name__ == "__main__":
    main()


# When checking with mypy, main() will be ignored because it's 'untyped'
# Include the --check-untyped-defs tag
# mypy --check-untyped-defs meows.py
