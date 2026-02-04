class Package:
    # Instantiate a package object
    def __init__(self, number, sender, recipient, weight):
        self.number = number
        self.sender = sender
        self.recipient = recipient
        self.weight = weight

    # Define the string form of the object
    def __str__(self):
        return f"Package {self.number}: {self.sender} to {self.recipient}, {self.weight}kg"
    
    def calculate_cost(self, cost_per_kg):
        return self.weight * cost_per_kg
        


def main():
    packages = [Package(1, "Alice", "Bob", 10), Package(2, "Bob", "Charlie", 5)]
    for package in packages:
        print(f"{package} costs ${package.calculate_cost(2)}")


if __name__ == "__main__":
    main()
