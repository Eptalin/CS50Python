import random


class Hat:
    # Class variable
    houses = ["Abba", "Barker", "Carter", "Kimble"]

    @classmethod
    def sort(cls, name):  # cls = class. Gives access to class variables
        print(f"{name} is in {random.choice(cls.houses)}")


def main():
    Hat.sort("Harry")


if __name__ == "__main__":
    main()
