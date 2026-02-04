def main():
    print(factorial(3))


def factorial(n): 
    # Base case we know the answer to.
    # This will allow the recursive loop to end.
    if n ==1:
        return 1
    # Recursive call of the function.
    return n * factorial(n-1)


if __name__ == "__main__":
    main()
