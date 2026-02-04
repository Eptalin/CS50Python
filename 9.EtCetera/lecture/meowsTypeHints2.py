def main():
    number: int = int(input("Number: "))
    meows: str = meow(number)
    print(meows, end="")


# (-> str) is a type hint for the function return value
# Python does not enforce type hints.
def meow(n: int) -> str:
    return "meow\n" * n


if __name__ == "__main__":
    main()
