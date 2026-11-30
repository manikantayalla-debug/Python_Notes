class Employee:

    def __init__(self,sal):
        self.__salary = sal

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self,sal):
        if sal <= 0:
            print("Invalid Salary!")
        else:
            self.__salary = sal
            print("Updated Salary:",self.__salary)

e1 = Employee(25000)
print(f"Salary: {e1.salary}")
e1.salary = 30000
e1.salary = 0
print(f"Final Salary: {e1.salary}")