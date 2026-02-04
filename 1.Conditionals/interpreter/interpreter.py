def main():
    expression = input("Expression: ").strip()
    x, y, z = expression.split(" ")
    x, z = float(x), float(z)

    match y:
        case "+":
            solution = x + z
        case "-":
            solution = x - z
        case "*":
            solution = x * z
        case "/":
            solution = x / z

    print(f"{solution:.1f}")


# Main Guard
if __name__ == "__main__":
    main()
