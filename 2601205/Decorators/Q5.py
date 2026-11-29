#created an decorator which adds some behavior
def decorator(func):
    #Need to pass the arugment in wrapper func if the original function acceps a arugment
    def wrapper(name):
        print("Greeting started")
        func(name)
    return wrapper

#Applied the decorator to greet function
@decorator
def greet(name):
    print(f"Hello {name}")

#calling decorated greet()
greet("Manikanta")