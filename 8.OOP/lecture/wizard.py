# Define parent/super class
class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Missing name")
        self.name = name


# Define child/sub classes
class Student(Wizard):
    def __init__(self, name, house):
        super().__init__(
            name
        )  # Call the parent class to take advantage of its features
        self.name = house


class Professor(Wizard):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject


def main():
    student = Student("Harry", "Barker")
    professor = Professor("Severus", "Philosphy")
    wizard = Wizard("Bob")


if __name__ == "__main__":
    main()
