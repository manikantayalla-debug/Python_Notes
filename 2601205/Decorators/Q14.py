#created an decorator which adds some behavior
def decorator(func):
    #passing a parameter in wrapper() cause the function we are decorating also needs a parameter
    def wrapper(n):
        #Printing a msg before and after func call
        print("Calculating cube")
        func(n)
        print("Completed calculation")
    return wrapper

#Applied the decorator to cube function
@decorator
def cube(x):
    print(x**3)

#calling decorated cube()
cube(5)