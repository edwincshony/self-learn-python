"""### 10. Prime number check

Check if a number is **prime or not** using a loop.
(Use `break` when you find a divisor.)"""

number = int(input("enter number: "))
is_prime = True
if number<=1:
    is_prime = False
for i in range(2,number):

    if number % i == 0:

        is_prime = False

        break

print(is_prime)