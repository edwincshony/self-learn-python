"""### 4. Multiplication table

Print the **multiplication table of a number** (user input)."""

number = int(input("enter number: "))

for i in range(1,11):

    print(f"{i} * {number} = {i*number}")