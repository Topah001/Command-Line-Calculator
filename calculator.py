"""A simple interactive command-line calculator."""


def calculate(operator: str, left: float, right: float) -> float:
    """Apply an arithmetic operator to two numbers."""
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        if right == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return left / right
    raise ValueError(f"Unsupported operator: {operator}")


def main() -> None:
    print("Command-Line Calculator")
    print("Supported operations: +, -, *, /")
    print("Enter q at the first-number prompt to quit.")

    while True:
        first_input = input("\nFirst number: ").strip()
        if first_input.lower() == "q":
            print("Goodbye!")
            return

        try:
            left = float(first_input)
            operator = input("Operation (+, -, *, /): ").strip()
            right = float(input("Second number: ").strip())
            result = calculate(operator, left, right)
        except ValueError as error:
            print(f"Invalid input: {error}")
            continue
        except ZeroDivisionError as error:
            print(error)
            continue

        print(f"Result: {result:.15g}")


if __name__ == "__main__":
    main()
