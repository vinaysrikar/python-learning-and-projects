
number1 = float(input("Enter the first number :"))
number2 = float(input("Enter the second number :"))
print(f"Addition:       {number1 + number2}")
print(f"Subtraction:    {number1 - number2}")
print(f"Multiplication: {number1 * number2}")
if number2 != 0:
    print(f"Division: {number1 / number2}")
else:
    print("Cannot divide by zero!")