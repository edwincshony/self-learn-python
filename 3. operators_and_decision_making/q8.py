"""### 🧠 Logical + Decision Making

8. Take a number and check:

   * if it is divisible by both 3 and 5 using logical operators."""

number = int(input("Enter number to check: "))

if number % 3 == 0 and number % 5 == 0:

    print("Divisible by both 3 and 5")

else:

    print("Not divisible")