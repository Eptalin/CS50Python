def main():
    fuel = get_fuel()

    if fuel <= 1:
        print("E")
    elif fuel >= 99:
        print("F")
    else:
        print(f"{fuel:.0f}%")


def get_fuel():
    while True:
        try:

            # Grab x and y from the input
            x, y = map(int, input("Fraction: ").split("/"))

            # Raise ValueError if numbers are negative, or x > y
            if x < 0 or y < 0 or x > y:
                raise ValueError

            # Return the fuel percentage
            return x / y * 100

        except (ValueError, ZeroDivisionError):
            pass


if __name__ == "__main__":
    main()
