while True:
    try:
        stop = input("Do you want to stop? (yes/no): ")
        if stop.lower() == "yes":
            print("Exiting the calculator. Goodbye!")
            break
        a = int(input("Enter a number: "))
        b = int(input("Enter another number: "))
        operation = input("Enter sign(+,-,*,/): ")
        if operation == "+":
            print(a, "+", b, "=", a + b)
        elif operation == "-":
            print(a - b)
        elif operation == "*":
            print(a, "*", b, "=", a * b)
        elif operation == "/":
            if b != 0:
                print(a, "/", b, "=", a / b)
        else:
            print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Invalid input. Please enter numeric values.")
