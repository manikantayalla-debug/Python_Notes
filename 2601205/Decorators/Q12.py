#created an decorator which adds some behavior
def decorator(func):
    #passing a parameter in wrapper() cause the function we are decorating also needs a parameter
    def wrapper(name):
        print("Verifying user")
        func(name)
    return wrapper

#Applied the decorator to greet function
@decorator
def greet(username):
    print(f"Welcome, {username}")

#calling decorated greet()
greet("Mani")