# exception = An event that interrupts the flow of a program
#             (ZeroDivisionError, TypeError, ValueError)
#             1. try, 2. except, 3. finally

try:
    number = int(input("Enter a number: "))
    print(1 / number)
except ZeroDivisionError:
    print(f"Cannot be divided by 0")
except ValueError:
    print("Enter only numbers please.")
except Exception:
    print("Something went wrong")
# finally block always executes regardless if there is an exception or not
finally:
    print("Do some cleanup here")



