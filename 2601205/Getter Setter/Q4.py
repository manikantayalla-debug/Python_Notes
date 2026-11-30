class Product:

    def __init__(self,price):
        self.__price = price

    @property
    def original_price(self):
        return self.__price

    @original_price.setter
    def original_price(self,price):
        if price < 0 :
            print("Invalid price!")
        else:
            self.__price = price
            print("Updated price:",self.__price)


    @property
    def discounted_price(self):
        return self.__price * 0.9

    @property
    def half_price(self):
        return self.__price * 0.5

    @property
    def clearance_price(self):
        return self.__price * 0.8


p1 = Product(5000)
print(p1.original_price)
print(p1.discounted_price)
print(p1.half_price)
print(p1.clearance_price)
p1.original_price = 10000
print(p1.original_price)
print(p1.discounted_price)
print(p1.half_price)
print(p1.clearance_price)

    