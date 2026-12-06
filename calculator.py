def calculator():
    while True:
        print("\n1. Add  2. Subtract  3. Multiply  4. Divide  5. Exit")
        choice = input("Choice (1-5): ")

        if choice == '5':
            print("Bye!")
            break

        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice!")
            continue

        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))

        if choice == '1':
            print("Result:", num1 + num2)
        elif choice == '2':
            print("Result:", num1 - num2)
        elif choice == '3':
            print("Result:", num1 * num2)
        else:
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Error! Cannot divide by zero.")

calculator()
