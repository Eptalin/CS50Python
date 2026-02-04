import random
from sys import exit


def main():

    # Prompt user for int between 1 and 100
    while True:
        try:
            n = int(input("Level: "))
        except ValueError:
            continue
        if n > 0 and n <= 100:
            break

    # Generate a random whole number between 1 and n
    rand_int = round(random.randint(1, n))

    # Prompt user to guess the value of rand_int
    counter = 0
    while True:

        # Validate input
        try:
            guess = int(input("Guess: "))
        except ValueError:
            continue
        if guess < 1 or guess > 100:
            continue

        # Increment guess counter
        counter += 1

        # Report result/hint
        if guess > rand_int:
            print("Too large!")
        elif guess < rand_int:
            print("Too small!")
        else:
            print("Just right!")
            print(f"{counter} guesses")
            exit(1)


if __name__ == "__main__":
    main()
