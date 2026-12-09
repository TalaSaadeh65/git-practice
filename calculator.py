def add_numbers(a, b):
    return a + b


def subtract_numbers(a, b):
    return a - b


def multiply_numbers(a, b):
    return a * b


if __name__ == "__main__":
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    print("Choose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    choice = input("Enter 1, 2, or 3: ")

    if choice == "1":
        result = add_numbers(first_number, second_number)
    elif choice == "2":
        result = subtract_numbers(first_number, second_number)
    elif choice == "3":
        result = multiply_numbers(first_number, second_number)
    else:
        print("Invalid choice.")
    if choice in ("1", "2", "3"):
        print(f"Result: {result}")
