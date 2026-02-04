import random


def main():

    level = get_level()
    score = 0
    for _ in range(10):
        # Generate sum
        x = generate_integer(level)
        y = generate_integer(level)
        solution = x + y
        attempts = 0

        # Repeatedly prompt for correct answer
        while True:
            # If they've made 3 attempts, show the solution and break
            if attempts >= 3:
                print(f"{x} + {y} = {solution}")
                break
            attempts += 1

            # Prompt for the answer and validate it
            try:
                response = int(input(f"{x} + {y} = "))
            except ValueError:
                print("EEE")
                continue
            if response == solution:
                score += 1
                break
            else:
                print("EEE")

    # Print final score after the 10 questions
    print(f"Score: {score}")


# Prompt user for number of digits (1-3)
def get_level():
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
        if level in range(1, 4):
            return level
    

# Generate a random int of n digits
def generate_integer(n):
    start = [0, 10, 100]
    number = int(random.randrange(start[n - 1], 10**n))  # 10**n is python's 10^10
    return number


if __name__ == "__main__":
    main()
