class Temperature:

    def __init__(self,cel):
        self.__celsius = cel

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self,cel):
        if cel < -273.15:
            print("Invalid temperature!")
        else:
            self.__celsius = cel
            print(f"Updated temperature : {self.__celsius}")

    @property
    def fahrenheit(self):
        f = (self.__celsius * 1.8) + 32
        return f

t1 = Temperature(25)
print(f"Celsius: {t1.celsius}")
print(f"Fahrenheit: {t1.fahrenheit}")
t1.celsius = 40
print(f"Fahrenheit: {t1.fahrenheit}")
t1.celsius = -300
print(f"Final Celsius: {t1.celsius}")

