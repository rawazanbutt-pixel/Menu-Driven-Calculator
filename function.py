
def calculator(a, b):

    addition = a + b
    subtraction = a - b
    multiplication = a * b
    division = a / b

    return addition, subtraction, multiplication, division


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = calculator(num1, num2)

print("Addition:", result[0])
print("Subtraction:", result[1])
print("Multiplication:", result[2])
print("Division:", result[3])