def main():
    # Prompt the user to enter their name
    # Store the inputted name in a variable called "name"
    name = input("What's your name? ")
    
    # Print the inputted name using an f-string
    print(f"Hello, {name}")


# Main guard
# Tells python which function to call when the user opens the file
if __name__ == "__main__":
    main()