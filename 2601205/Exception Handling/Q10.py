# ```python
# try:
#     a = int("10")
#     b = int("hello")
#     c = 10 / 0
# except ZeroDivisionError:
#     print("Zero")
# except ValueError:
#     print("Value")
# else:
#     print("Else")
# finally:
#     print("Finally")
# print("End")
# ```
# Explain why that output appears.
# ---


"""
O/P:
Value
Finally
End

Explaination:
inside try block converting a string to int will raise ValueError and skip rest of try block and the ValueError except block will catch ValueError and print 'Value'
after that finally block will execute and print 'Finally', as print("End") is outside any indentation it will execute after finally block and it will print 'End'
"""