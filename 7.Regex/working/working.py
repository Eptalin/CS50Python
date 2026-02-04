import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # Define the pattern 'HH:MM AM/PM to HH:MM AM/PM'
    pattern = r"^(\d{1,2})(?:\:(\d{2}))? (AM|PM) to (\d{1,2})(?:\:(\d{2}))? (AM|PM)$"

    # If there is a match, grab the times
    if not (match := re.search(pattern, s, re.I)):
        raise ValueError("Wrong format. Expected HH:MM AM/PM to HH:MM AM/PM")
    h1, m1, tag1, h2, m2, tag2 = match.groups()

    # Ensure hour has no leading zero
    if h1.startswith("0") or h2.startswith("0"):
        raise ValueError("Do not include leading zeroes on the hour")

    # Ensure hour is within range 1-12, being careful of 12 o'clock
    h1, h2 = map(int, (h1, h2))
    if not (1 <= h1 <= 12 and 1 <= h2 <= 12):
        raise ValueError("Hour should be within 1 and 12")
    if tag1 == "PM" and h1 != 12:
        h1 += 12
    elif tag1 == "AM" and h1 == 12:
        h1 = 0
    if tag2 == "PM" and h2 != 12:
        h2 += 12
    elif tag2 == "AM" and h2 == 12:
        h2 = 0

    # Ensure minutes are within range 0-59
    if m1 and not 0 <= int(m1) < 60:
        raise ValueError("Minute should be within 0 - 59")
    elif not m1:
        m1 = "00"
    if m2 and not 0 <= int(m2) < 60:
        raise ValueError("Minute should be within 0 - 59")
    elif not m2:
        m2 = "00"

    # Return the times in 24-hour format
    return f"{h1:02}:{m1} to {h2:02}:{m2}"


if __name__ == "__main__":
    main()
