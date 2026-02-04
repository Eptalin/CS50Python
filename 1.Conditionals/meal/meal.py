def main():
    time = convert(input("What time is it? "))

    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")


def convert(time):

    parts = time.split()
    t = parts[0]
    tag = parts[1] if len(parts) == 2 else None
    h, m = map(int, t.split(":"))  # map(function, list) run function on all items
    h += 12 if tag == "pm" else 0

    return h + m / 60


if __name__ == "__main__":
    main()
