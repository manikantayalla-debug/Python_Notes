#created an decorator which adds some behavior
def message_decorator(func):
    def wrapper():
        print("Starting execution")
        func()
        print("Execution completed")
    return wrapper

#Applied the decorator to display function
@message_decorator
def display():
    print("Welcome to Python")

#calling decorated display()
display()