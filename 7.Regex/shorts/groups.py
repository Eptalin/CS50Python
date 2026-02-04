import re


def main():
    locations = {
        "+1": "United States and Canada",
        "+62": "Indonesia",
        "+505": "Nicaragua",
    }

    # Name capture groups using (?P<name> )
    pattern = r"(?P<country_code>\+\d{1,3}) \d{3}-\d{3}-\d{4}"
    number = input("Number: ")

    if matches := re.search(pattern, number):
        print(f"Valid for {locations[matches.group("country_code")]}")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()

# Test phone number: 697-495-1000
