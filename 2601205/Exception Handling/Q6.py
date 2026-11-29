n = input("Enter a number: ")
#writing the risky code inside try block
try:
    n = int(n)
    print(100/n)
#catching value and zero division errors in their respective except blocks
except ValueError:
    print("Error: Enter an integer value!")
except ZeroDivisionError as e:
    print("Error: Cannot divide a no by zero!")
finally:
    print("Calculation completed")