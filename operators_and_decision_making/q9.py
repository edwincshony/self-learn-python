"""### 🔄 match...case (Python 3.10+)

9. Take a number (1–7) and print the day of the week using `match...case`."""

day = int(input("Enter number: "))

match day:

    case 1: print("Sunday")
    case 2: print("mon")
    case 3: print("tue")
    case 4: print("wed")
    case 5: print("thurs")
    case 6: print("fri")
    case 7: print("sat")
    case _: print("Invalid ...")