"""### 🔍 Relational Operators

2. Take two numbers from the user and check:

   * which one is greater, or if both are equal."""

num1 = int(input("enter number1: "))
num2 = int(input("enter number2: "))

if num1 == num2:

    print("Both are equal")

elif num1 > num2:

    print(num1,"is greater")

else:

    print(num2,"is greater")