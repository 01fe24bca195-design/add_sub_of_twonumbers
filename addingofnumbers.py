def arithmetic_operations(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    # Prevent division by zero
    division = a / b if b != 0 else "Undefined (division by zero)"
    return addition, subtraction, multiplication, division

# Example usage
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

add, sub, mul, div = arithmetic_operations(num1, num2)

print(f"Addition: {add}")
print(f"Subtraction: {sub}")
print(f"Multiplication: {mul}")
print(f"Division: {div}")