class BankAccount:

    def __init__(self,bal):
        self.__balance = bal

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self,bal):
        if bal < 0:
            print("Invalid balance!")
        else:
            self.__balance = bal
            print("Updated Balance:",self.__balance)


b1 = BankAccount(5000)
print(f"Balanace: {b1.balance}")
b1.balance = 8000
b1.balance = -1000
print(f"Final Balance: {b1.balance}")