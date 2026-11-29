# **8. Predict the Output**  
# Write the output of this code and explain when each function is called.

# ```python
# def decorator(func):
#     def wrapper(x):
#         print("Before")
#         func(x)
#     return wrapper

# @decorator
# def show(x):
#     print(x * 2)

# show(5)
# ```

"""
O/P:
    Before
    10

Explaination :
    the decorated show() will call the wrapper function with passed argument and it will print 'Before' then the show() is called with the given arugment which will print 10
"""