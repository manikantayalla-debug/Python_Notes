#created an decorator which adds some behavior
def student_decorator(func):
    def wrapper():
        print("Student information")
        func()

    return wrapper

#Applied the decorator to display function
@student_decorator
def student():
    print("Name : Manikanta Yalla & Division : B")

#calling decorated display student()
student()

