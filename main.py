import sys
print("Welcome to calculator.py")

while True:
    options=["1. Plus.","2. Subtract." ,"3. Multiplication.","4. Division.","5. Exit."]
    for op in options:
        print(op)
    try:
        option = int(input("Choose any operation: "))
        if option == 5:
            print("Closing program..")
            break
        num1 = float(input("Type any number: "))
        num2 = float(input("Type another number: "))
        if option == 1:
            print(f"Plus: {num1 + num2}")
            print("---------------------")
        elif option == 2:
            print(f"Subtract: {num1 - num2}")
            print("---------------------")
        elif option == 3:
            print(f"Multiplication: {num1 * num2}")
            print("---------------------")
        elif option == 4:
            print(f"Division: {num1 / num2}")
            print("---------------------")
        else:
            print("Invalid action!")
    except ZeroDivisionError:
        print("Cant handle zero division")
    except:
        print("Invalid input, returning to menu")
print("Program terminated.")