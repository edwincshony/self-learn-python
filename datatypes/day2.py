"""🔢 Basic Data Types
"""
"""What is the data type of the value 25?  
"""
int

"""Convert the string "100" into an integer.      
"""
num = int("100")
print(type(num))

"""What will be the output of type(3.14)?  
"""
"float"

"""Convert the integer 10 into a float. 
"""
num = float(10)
print(type(num))

"""What is the boolean value of 0 in Python?  
"""
False

"""🔤 Strings
"""
"""Write a Python statement to print the length of the string "Hello World".  
"""
print(len("Hello World"))

"""📦 Collections
"""
"""Create a list with 3 integers and print the second element.  
"""
lst = [1,2,3]
print("second element",lst[2]) 

"""What is the difference between a tuple and a list? (basic conceptual)  
"""
"""Lists are mutable; tuples are immutable.
"""
"""Create a dictionary with keys "name" and "age" and assign values.  
"""
d = {"name": "edwin", "age": 22}
print(d)

"""Convert a list  into a set and explain the result. 
"""
lst = [1,2,3]
set_rst = set(lst)
print(set_rst)
# Result: {1, 2, 3} (sets remove duplicates)