"""### 9. Count digits (while loop)

Take a number as input and **count how many digits** it has using a `while` loop."""

number = int(input("enter number: "))

count = 0

if number == 0:
    count = 1

while number!=0:

    ld = number % 10

    count += 1

    number //= 10

print(count)

