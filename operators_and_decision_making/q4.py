"""### 📦 Membership Operators

4. Given a list `[10, 20, 30, 40]`, check:

   * if a number entered by the user is in the list or not."""

lst = [10, 20, 30, 40]

target = int(input("enter number to check: "))

is_present = True

for num in lst:

    if target not in lst:

        is_present = False

        break

if is_present == True:

    print("Number in list")

else:

    print("Not present")