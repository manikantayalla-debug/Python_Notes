#created an decorator which adds some behavior
def decorator(func):
    #passing *args because the original function takes multiple arguments
    def wrapper(*args):
        print("Addition is being performed")
        #calling original function with arugments
        return func(*args)

    return wrapper

#Applied the decorator to add function
@decorator
def add(a,b):
    return a + b

#calling decorated add() and printing returned value
print(add(4,4))