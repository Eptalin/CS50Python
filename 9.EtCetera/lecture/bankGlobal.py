# Global variable
balance = 0


def main():
    print(f"Balance: {balance}")
    deposit(100)
    withdraw(50)
    print(f"New Balance: {balance}")


def deposit(n):
    global balance  # Give access to balance
    balance += n


def withdraw(n):
    global balance
    balance -= n


if __name__ == "__main__":
    main()
