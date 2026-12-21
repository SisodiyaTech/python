num1 = int(input("Enter your first number"))
num2 = int(input ("Enter your second number"))

operator = input ("Enter what to do")

if(operator == "sum"):
    print (num1 + num2)
elif (operator == "multiply"):
    print(num1 * num2)
elif (operator == "minus"):
    print(num1 - num2)
elif (operator == "division"):
    print(num1 / num2)
else:
    print("Invalid operator")