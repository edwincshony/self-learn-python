"""### 🆔 Identity Operators

5. Create two variables:

   * one assigned directly (`a = [1,2,3]`)
   * one copied (`b = a`, `c = [1,2,3]`)
   * check `a is b` and `a is c` and explain the output."""

a = [1,2,3]

b = a

c = [1,2,3]

print(a is b) #True because no new object created
print(a is c) #False because  new object c created

