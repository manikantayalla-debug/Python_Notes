#created an decorator which adds some behavior
def decorator(func):
    #passing two parameters in wrapper() cause the function we are decorating also needs two parameter
    def wrapper(a,b):
        print("Calculator started")
        func(a,b)
        print("Calculator finished")

    return wrapper

#Applied the decorator to calculate function
@decorator
def calculate(n1,n2):
    print(f"Sum : {n1+n2}\
        Difference: {abs(n1-n2)}\
        Product: {n1*n2}")

#calling decorated calculate()
calculate(5,10)