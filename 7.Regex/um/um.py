import re


def main():
    print(count(input("Text: ")))


def count(s):
    pattern = r"\bum\b"  # \b matches any non-word character (makes sure "um" is its own word)
    matches = re.findall(pattern, s, re.I)
    
    return len(matches)


if __name__ == "__main__":
    main()
