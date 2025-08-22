def display_binary(number):
    """Converts an integer to its binary representation."""
    return bin(number).replace("0b", "")

def perform_bitwise_operation(op_type, num1, num2=None):
    """Performs the selected bitwise operation."""
    if op_type == '&':
        result = num1 & num2
        operation_str = f"{num1} & {num2}"
    elif op_type == '|':
        result = num1 | num2
        operation_str = f"{num1} | {num2}"
    elif op_type == '^':
        result = num1 ^ num2
        operation_str = f"{num1} ^ {num2}"
    elif op_type == '~':
        result = ~num1
        operation_str = f"~{num1}"
    elif op_type == '<<':
        result = num1 << num2
        operation_str = f"{num1} << {num2}"
    elif op_type == '>>':
        result = num1 >> num2
        operation_str = f"{num1} >> {num2}"
    else:
        return None, None, None

    return result, operation_str, op_type

def main():
    """Main function to run the bitwise operations program."""
    while True:
        print("\nBitwise Operations Menu:")
        print("1. AND (&)")
        print("2. OR (|)")
        print("3. XOR (^)")
        print("4. NOT (~)")
        print("5. Left Shift (<<)")
        print("6. Right Shift (>>)")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '7':
            print("Exiting program.")
            break

        try:
            num1 = int(input("Enter the first integer: "))
            op_symbol = ''
            num2 = None

            if choice in ['1', '2', '3', '5', '6']:
                num2 = int(input("Enter the second integer: "))

            if choice == '1':
                op_symbol = '&'
            elif choice == '2':
                op_symbol = '|'
            elif choice == '3':
                op_symbol = '^'
            elif choice == '4':
                op_symbol = '~'
            elif choice == '5':
                op_symbol = '<<'
            elif choice == '6':
                op_symbol = '>>'
            else:
                print("Invalid choice. Please try again.")
                continue

            result, operation_str, op_type = perform_bitwise_operation(op_symbol, num1, num2)

            if result is not None:
                print(f"\nOperation: {operation_str}")
                print(f"Decimal Result: {result}")
                print(f"Binary Result: {display_binary(result)}")
            else:
                print("Error performing operation.")

        except ValueError:
            print("Invalid input. Please enter integers only.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()