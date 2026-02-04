def main(ab):
    x = get_int(ab)
    print(f"your response {x}")

def get_int(prompt):
    while True:
        try:
            x = input(prompt)
            y = int(x)
        
        except ValueError:
            print(f"'{x}' is not an integer")

        else:
            return y
        
main("What's x? ")
