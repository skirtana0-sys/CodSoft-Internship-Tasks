import math

history = []

while True:

    print("\n" + "=" * 50)
    print("      ADVANCED SMART CALCULATOR")
    print("=" * 50)

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Percentage")
    print("6. Power")
    print("7. Square Root")
    print("8. Factorial")
    print("9. Even/Odd Check")
    print("10. Largest Number")
    print("11. View History")
    print("12. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))
        result = a + b
        print("Result =", result)
        history.append(f"{a} + {b} = {result}")

    elif choice == "2":
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))
        result = a - b
        print("Result =", result)
        history.append(f"{a} - {b} = {result}")

    elif choice == "3":
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))
        result = a * b
        print("Result =", result)
        history.append(f"{a} * {b} = {result}")

    elif choice == "4":
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))

        if b == 0:
            print("Cannot Divide By Zero")
        else:
            result = a / b
            print("Result =", result)
            history.append(f"{a} / {b} = {result}")

    elif choice == "5":
        value = float(input("Enter Value: "))
        total = float(input("Enter Total: "))

        result = (value / total) * 100

        print(f"Percentage = {result:.2f}%")

        history.append(f"Percentage({value}/{total}) = {result:.2f}%")

    elif choice == "6":
        base = float(input("Enter Base Number: "))
        power = float(input("Enter Power: "))

        result = base ** power

        print("Result =", result)

        history.append(f"{base}^{power} = {result}")

    elif choice == "7":
        num = float(input("Enter Number: "))

        if num < 0:
            print("Square Root Not Possible")
        else:
            result = math.sqrt(num)

            print("Result =", result)

            history.append(f"√{num} = {result}")

    elif choice == "8":
        num = int(input("Enter Number: "))

        if num < 0:
            print("Factorial Not Possible")
        else:
            result = math.factorial(num)

            print("Factorial =", result)

            history.append(f"Factorial({num}) = {result}")

    elif choice == "9":
        num = int(input("Enter Number: "))

        if num % 2 == 0:
            print("Even Number")
            history.append(f"{num} is Even")
        else:
            print("Odd Number")
            history.append(f"{num} is Odd")

    elif choice == "10":
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))

        if a > b:
            print("Largest =", a)
            history.append(f"Largest = {a}")
        else:
            print("Largest =", b)
            history.append(f"Largest = {b}")

    elif choice == "11":
        print("\n===== HISTORY =====")

        if len(history) == 0:
            print("No History Found")

        else:
            for item in history:
                print(item)

    elif choice == "12":
        print("Thank You For Using Smart Calculator")
        break

    else:
        print("Invalid Choice")