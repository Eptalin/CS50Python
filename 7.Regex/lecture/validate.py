import re


def main():

    email = input("What's your email? ").strip()

    # r"" is a raw string, which allows us to escape characters using \ more easily
    # \w is alphanumeric and underscore
    # ()? for optional patterns
    if re.search(r"^\w+@(\w\.)?\w+\.edu$", email, re.I):
        print("valid")
    else:
        print("invalid")


if __name__ == "__main__":
    main()
