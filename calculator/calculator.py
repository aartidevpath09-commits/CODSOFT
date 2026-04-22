while True:
    # Step 1: Input numbers
    num1 = float(input("\nEnter first number: "))
    num2 = float(input("Enter second number: "))

    # Step 2: Menu
    print("\nChoose operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = int(input("Enter your choice (1/2/3/4): "))

    # Step 3: Calculation
    if choice == 1:
        result = num1 + num2
        print(f"The addition of {num1} and {num2} is {result}")

    elif choice == 2:
        result = num1 - num2
        print(f"The subtraction of {num1} and {num2} is {result}")

    elif choice == 3:
        result = num1 * num2
        print(f"The multiplication of {num1} and {num2} is {result}")

    elif choice == 4:
        if num2 != 0:
            result = num1 / num2
            print(f"The division of {num1} by {num2} is {result}")
        else:
            print("Error: Division by zero is not allowed")

    else:
        print("Invalid choice!")

    # Step 4: Continue or Exit
    again = input("\nDo you want to calculate again? (yes/no): ").lower()

    if again != "yes":
        print("Thank you for using calculator 🙌")
        break