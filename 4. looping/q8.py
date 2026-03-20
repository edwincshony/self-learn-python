"""### 8. First multiple of 7

Find the **first number between 1 and 100 divisible by 7 and 5**, then stop the loop using `break`."""

for i in range(1,101):

    if i % 7 == 0 and i % 5 == 0:

        print(i)

        break