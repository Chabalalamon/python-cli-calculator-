def calculator():
    while True:
        print("\nMenu:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")

        choice = input("Choose an operation (1/2/3/4):").strip()

        if choice not in ["1", "2", "3","4"]:
            print("Invalid choice. Please select 1, 2, 3, or 4.")
            again = input("Do you want to try again? (y/n): ").strip().lower()
            if again != "y":
                break
            continue
        operation_success = False

        try:
            num1: float = float(input("Enter the first number:"))
            num2: float = float(input("Enter the second number:"))

            if choice == "1":
                result= num1 + num2
                symbol = "+"
            elif choice == "2":
                result= num1 - num2
                symbol = "-"
            elif choice == "3":
                result = num1 * num2
                symbol = "*"
            elif choice == "4":
                if num2 == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                result = num1 / num2
                symbol = "/"

        except ValueError:
            print("Invalid input! Please enter valid numbers.")
        except ZeroDivisionError as e:
            print("Error: Division by zero is not allowed.")
        except Exception as e:
            print(f"An error occurred: {e}")
        else:
            print(f"Result:{num1} {symbol} {num2} = {result}")
            operation_success = True
        finally:
                if operation_success:
                    print("status: operation completed successfully.")
                else:
                    print("status: operation failed")
                again = input("\nDo you want to perform another operation? (y/n): ").strip().lower()
                if again != "y":
                    print("Exiting the calculator. Goodbye!")
                    break
if __name__ == "__main__":
    calculator() 
