# Taking input
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))

# Asking for operation
ask = input("Which operation you want to do? (addition/subtraction/multiplication/division): ")

# Addition
if ask == "addition":
    def add():
        sol = num1 + num2
        print("The addition is:", sol)
    add()

# Subtraction
elif ask == "subtraction":
    def sub():
        m = num1 - num2
        print("The subtraction is:", m)
    sub()

# Multiplication
elif ask == "multiplication":
    def mul():
        result = num1 * num2
        print("The multiplication is:", result)
    mul()

# Division
elif ask == "division":
    def div():
        if num2 != 0:
            result = num1 / num2
            print("The division is:", result)
        else:
            print("Error: Division by zero is not allowed.")
    div()

# Invalid input
else:
    print("Invalid operation! Please choose addition, subtraction, multiplication, or division.")
