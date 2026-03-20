"""### 7. Skip specific values (continue)

Print numbers from 1 to 20, but **skip multiples of 3** using `continue`."""

for i in range(1,21):

    if i % 3 == 0:

        continue

    print(i)
