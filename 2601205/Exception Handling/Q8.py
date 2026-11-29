#Created an custom exception
class InsufficientBalanceError(Exception):
    pass


balance = 10000

#writing risky code inside try block and raising custom exception if withdrawal_amount > balance
try:
    withdrawal_amount = int(input("Enter withdrawal amount: "))
    if withdrawal_amount > balance:
        raise InsufficientBalanceError("Insufficient Account Balance!")
#Catching custom exception and printing user friendly msg
except InsufficientBalanceError as e:
    print(f"Error: {e}")
#If there are no isses in try block updating balance and displaying it
else:
    balance = balance - withdrawal_amount
    print("Your updated balance:",balance)
#Finally block to indicate end of prog
finally:
    print("Thank you for banking with us")