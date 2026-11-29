#created an decorator which adds some behavior
def decorator(func):
    #passing a parameter in wrapper() cause the function we are decorating also needs a parameter
    def wrapper(x):
        print("Square calculation started")
        #Storing the returned value of square(x) in val
        val = func(x)
        #Printing val
        print(val)
    return wrapper

#Applied the decorator to square function
@decorator
def square(n):
    return n * n

#calling decorated square()
square(5)