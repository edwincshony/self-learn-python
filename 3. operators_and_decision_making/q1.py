"""### 🧮 Arithmetic Operators

1. Write a program to take two numbers and print:

   * their sum, difference, product, division, floor division, remainder, and power."""

num1 = int(input("enter number1: "))
num2 = int(input("enter number2: "))

sum = num1 + num2
diff = num1 - num2
pro = num1 * num2
div = num1 / num2
f_div = num1 // num2
rem = num1 % num2
power = num1 ** num2

print(f"Sum: {sum}, Diff: {diff}, Product: {pro}, Division: {div}, Floor Division: {f_div}, Remainder: {rem}, Power: {power}")
