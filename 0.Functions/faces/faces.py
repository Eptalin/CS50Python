def main():
    text = input()
    print(convert(text))


def convert(input):
    output = input.replace(":)", "🙂")
    output = output.replace(":(", "🙁")
    return output


if __name__ == "__main__":
    main()
