#created an decorator which adds some behavior
def decorator(func):
    #passing a parameter in wrapper() cause the function we are decorating also needs a parameter
    def wrapper(n):
        print("Number checking started")
        func(n)

    return wrapper

#Applied the decorator to odd_or_even function
@decorator
def odd_or_even(n):
    if n%2==0:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")

#calling decorated odd_or_even()
odd_or_even(8)