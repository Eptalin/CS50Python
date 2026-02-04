def main():
    students = [
        {"name": "Amy", "house": "Dunder"},
        {"name": "Bob", "house": "Abba"},
        {"name": "Cid", "house": "Carter"},
        {"name": "Dio", "house": "Barker"},
        {"name": "Edd", "house": "Barker"},
        {"name": "Fia", "house": "Abba"},
    ]

    houses = set()
    for student in students:
        houses.add(student["house"])

    for house in sorted(houses):
        print(house)


if __name__ == "__main__":
    main()