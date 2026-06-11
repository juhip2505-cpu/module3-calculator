from calculator.operations import add, subtract, multiply, divide


def main():
    print("Welcome to the Calculator!")

    while True:
        print("\nAvailable operations:")
        print("add")
        print("subtract")
        print("multiply")
        print("divide")
        print("quit")

        operation = input("Choose an operation: ").lower()

        if operation == "quit":
            print("Goodbye!")
            break

        if operation not in ["add", "subtract", "multiply", "divide"]:
            print("Invalid operation.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if operation == "add":
                result = add(num1, num2)

            elif operation == "subtract":
                result = subtract(num1, num2)

            elif operation == "multiply":
                result = multiply(num1, num2)

            else:
                result = divide(num1, num2)

            print(f"Result: {result}")

        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main() 
    