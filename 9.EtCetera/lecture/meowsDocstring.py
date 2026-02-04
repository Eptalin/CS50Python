def main():
    number: int = int(input("Number: "))
    meows: str = meow(number)
    print(meows, end="")


def meow(n: int) -> str:
    # Docstring is used to produce documentation for other developers.
    # You can use tools to convert these into pdf's, etc.
    """
    Meow n times.

    :param n: Number of times to meow.
    :type n: int
    :raise TypeError: If n is not an int
    :returns: A string of n meows, one per line
    :rtype: str
    """
    return "meow\n" * n


if __name__ == "__main__":
    main()
