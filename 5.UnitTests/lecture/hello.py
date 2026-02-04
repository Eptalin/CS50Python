def main():
    name = input("What's your name? ")
    print(hello(name))


# Pytest requires something to be returned to test
def hello(to="world"):
    return f"hello, {to}"


if __name__ == "__main__":
    main()

