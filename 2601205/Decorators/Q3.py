#created an decorator which adds some behavior
def simple_decorator(func):
    def wrapper():
        print("Starting execution")
        func()

    return wrapper

def show_message():
    print("Message")

#Applied the decorator to display function
#its the same as @show_message anotation
show_message = simple_decorator(show_message)

#calling decorated show_message()
show_message()