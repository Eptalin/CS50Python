class Student:
    # Initialise an instance of the class (new object)
    def __init__(self, name, house):
        # Instance variables
        self.name = name
        self.house = house

    # String function
    def __str__(self):
        return f"{self.name} is in {self.house}"
    
    # Class method which grabs user input to instantiate a Student object
    @classmethod
    def get(cls):
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)


def main():

    student = Student.get()
    print(student)


if __name__ == "__main__":
    main()