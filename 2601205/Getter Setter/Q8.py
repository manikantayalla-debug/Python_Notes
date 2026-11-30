class Laptop:

    def __init__(self,price):
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self,val):
        if val <= 0:
            print("Invalid price!")
        else:
            self.__price = val
            print("Updated Price:",self.__price)

    @property
    def discounted_price(self):
        return self.__price * 0.85

    @property
    def half_price(self):
        return self.__price * 0.5



l1 = Laptop(60000)
print(l1.price)
print(l1.discounted_price)
print(l1.half_price)
l1.price = 80000
print(l1.price)
print(l1.discounted_price)
print(l1.half_price)
l1.price = -1000
print("Final price:",l1.price)