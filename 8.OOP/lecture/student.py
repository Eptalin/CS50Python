class Student:
    # Initialise an instance of the class (new object)
    def __init__(self, name, house):
        # Class instance variables (Due to getter/setter, actually called "_name")
        self.name = name
        self.house = house

    # Getters (@property) and Setters (@__.setter)
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:
            raise ValueError("Missing name")
        self._name = name

    @property
    def house(self):
        return self._house

    @house.setter
    def house(self, house):
        if house not in ["Abba", "Barker", "Carter"]:
            raise ValueError("Invalid house")
        self._house = house

    # String function
    def __str__(self):
        return f"{self.name} is in {self.house}"


def main():

    student = get_student()

    if student.name == "Sam":
        student.house = "Kimble"

    print(student)


def get_student():
    return Student(input("Name: "), input("House: "))


if __name__ == "__main__":
    main()
