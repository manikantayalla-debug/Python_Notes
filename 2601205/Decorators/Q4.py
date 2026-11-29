# def decorator(func):
#     def wrapper():
#         print("First")
#         func()
#         print("Last")
#     return wrapper

# @decorator
# def display():
#     print("Middle")

# display()



"""
o/p :
    First
    Middle
    Last

Explaination : display call first goes to the decorator function then wrapper() begins executing and prints First then the display() is called and Middle is printed and finally Last is printed.
"""