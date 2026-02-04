import re


def main():
    code = input("Hexadecimal Colour Code: ")
    
    # Solely accepts 7 character inputs. # followed by 6 characters within 0-f range.
    pattern = r"^#[0-9a-f]{6}$"

    if matches := re.search(pattern, code, re.I):
        print(f"Valid. Matched with {matches.group()}")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()