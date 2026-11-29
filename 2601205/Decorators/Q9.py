#created an decorator which adds some behavior
def decorator(func):
    #passing marks parameter in wrapper cause the function we are decorating also needs a parameter
    def wrapper(marks):
        print("Checking result")
        func(marks)
    return wrapper

#Applied the decorator to result function
@decorator
def result(marks):
    if marks >=40:
        print("Student has passed")
    else:
        print("Student has failed")


#calling decorated result()
result(30)