"""
### 🔗 Combined Concepts

10. Take a username and password:

* check if username is in a predefined list
* AND password matches
* print login success or failure
"""
users = {
    "edwin": "1234",
    "dijo": "abcd",
    "akshay": "pass"
}

username = input("Enter username: ")
password = input("Enter password: ")

if username in users and users[username] == password:
    print("Login successful")
else:
    print("Login failed")