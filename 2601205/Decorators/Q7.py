#created an decorator which adds some behavior
def decorator(func):
    #passing 2 parameters to wrapper because the original function also has 2 parameters
    def wrapper(a,b):
        print("Multiplication is being performed")
        #calling original function with arugments and returning returned value
        return func(a,b)
    return wrapper

#Applied the decorator to multiply function
@decorator
def multiply(a,b):
    return a * b

#calling decorated multiply() and printing returned value
print(multiply(4,4))