import math

print("Simple Calculator")
print("Operations: +  -  *  /  sqrt")

# Take input
operator = input("Enter operator (+, -, *, /, sqrt): ")

# Square root needs only one number
if operator == "sqrt":
    num = float(input("Enter number: "))
    
    if num >= 0:
        result = math.sqrt(num)
    else:
        result = "Error! Square root of negative number."

else:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error! Division by zero."
    else:
        result = "Invalid operator"

print("Result:", result)
