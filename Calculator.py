a = int(input("Enter 1st Number: "))
operator = input("Enter the Operator: ")
b = int(input("Enter 2nd Number: "))

def calculator(a, operator, b):

    if operator == "+":
       print("The Result Of", a, "+", b, "is:", a + b)
    elif operator == "-":
       print("The Result Of", a, "-", b, "is:", a - b)
    elif operator == "*":
       print("The Result Of", a, "*", b, "is:", a * b)
    elif operator == "/":   
      if b != 0:
        print("The Result Of", a, "/", b, "is:", a / b)
      else:
        print("Error: Division by zero is not allowed.")
    elif operator == "%":
       if b != 0:
        print("The Result Of", a, "%", b, "is:", a % b)
       else:
        print("Error: Division by zero is not allowed.")
    elif operator == "**":
       print("The Result Of", a, "**", b, "is:", a ** b)
    elif operator == "//":
      if b != 0:
        print("The Result Of", a, "//", b, "is:", a // b)
      else:
        print("Error: Division by zero is not allowed.")
    else:
        print("Invalid operator. Please use one of the following: +, -, *, /, %, **, //.")

calculator(a, operator, b)
