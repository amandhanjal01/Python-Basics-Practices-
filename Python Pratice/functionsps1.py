def greatest(a, b, c):
    if (a > b) and (a > c):
        print("a is greatest")
    elif (b > a) and (b > c):
        print("b is greatest")
    else:
        print("c is greatest")

# Taking inputs from user
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

# Call the function with user input
greatest(a, b, c)
