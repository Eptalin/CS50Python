def main():
    while True:
        try:
            fuel = convert(input("Fraction: "))
            break
        except (ValueError, ZeroDivisionError):
            pass
    print(gauge(fuel))


def convert(fraction):
    # Grab x and y from the input
    x, y = map(int, fraction.split("/"))

    # Raise ZeroDivisionError if Y is 0
    if y == 0:
        raise ZeroDivisionError

    # Raise ValueError if x is negative, or x > y
    if x < 0 or x > y or y < 0:
        raise ValueError

    # Return the fuel percentage
    return x / y * 100


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage:.0f}%"


if __name__ == "__main__":
    main()
