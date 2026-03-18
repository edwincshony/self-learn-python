"""### 🔗 Logical Operators

3. Ask the user for age and citizenship status (True/False):

   * print if the person is eligible to vote (age ≥ 18 AND citizen)."""

age = int(input("enter age: "))
c_status = input("enter citizenship status: ")

if age >= 18 and c_status == "india":

    print("Eligible to vote")

else:

    print("Not eligible to vote")