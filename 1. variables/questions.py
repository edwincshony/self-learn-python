"""Create a variable name and store your name. Print it.
"""

name = "edwin"
print(name)

"""Store two numbers in variables and print their sum.
"""

a = 10
b = 20
print(a + b)

"""Store your age in a variable and print: "I am X years old"
"""

age = 18
print("I am", age, "years old")


"""Swap two variables a and b and print them.
"""

a = 5
b = 10
a, b = b, a
print(a, b)


"""Store a number and print its square.
"""

n = 6
print(n ** 2)


"""Store first name and last name separately and print full name.
"""

first = "edwin"
last = "c shony"
print(first + " " + last)


"""Store length and width, calculate area of rectangle.
"""

length = 5
width = 3
print(length * width)

"""Store a number and print whether it is positive or negative.
"""

n = -4
if n >= 0:
    print("Positive")
else:
    print("Negative")


"""Store temperature in Celsius and convert to Fahrenheit.
"""

c = 25
f = (c * 9/5) + 32
print(f)

"""Store three numbers and print the largest one.
"""

a = 10
b = 25
c = 15
print(max(a, b, c))