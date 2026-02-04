import re


def main():
    
    name = input("What's your full name? ").strip()

    # := (walrus operator) First assigns the value to matches, then checks the boolean
    # () are capturing groups which can be accessed through matches
    if matches := re.search(r"^([\w\-\']+), *([\w\-\']+)$", name, re.I):
        name = f"{matches.group(2)} {matches.group(1)}"

    print(f"Hello, {name}")


if __name__ == "__main__":
    main()
