# ## Question 7 — Find the Mistake

# The following code contains a mistake. Identify and correct it.

# ```python
class Student:
    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value


s1 = Student(80)
print(s1.marks)
# ```

# Explain why the code does not work correctly and how the getter should return the stored value.

"""
Explaination : 
problem: the return self.marks is referencing the getter method and causing recusion...
Fix: that attribute is private so to access we use self.__marks
"""
