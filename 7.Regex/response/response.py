from validator_collection import checkers


def main():
    message = "Valid" if checkers.is_email(input("What's your email address? ")) else "Invalid"
    print(message)


if __name__ == "__main__":
    main()