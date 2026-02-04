class Vault():
    def __init__(self, galleons=0, sickles=0, knuts=0):
        self.galleons = galleons
        self.sickels = sickles
        self.knuts = knuts

    def __str__(self):
        return f"{self.galleons} galleons, {self.sickels} sickels, {self.knuts} knuts"
    
    # Overload "+" (Define what happens when we add to Vaults together)
    def __add__(self, other):
        galleons = self.galleons + other.galleons
        sickels = self.sickels + other.sickels
        knuts = self.knuts + other.knuts
        return Vault(galleons, sickels, knuts)

def main():
    potter = Vault(100, 50, 25)
    print(potter)

    weasley = Vault(25, 50, 100)
    print(weasley)

    total = potter + weasley
    print(total)


if __name__ == "__main__":
    main()
