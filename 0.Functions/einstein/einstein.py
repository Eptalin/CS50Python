def main():
    while True:
        try:
            mass = int(input("m: "))
        except ValueError:
            continue
        break

    print(mass * 300000000**2)


if __name__ == "__main__":
    main()
