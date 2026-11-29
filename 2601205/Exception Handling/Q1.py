### Q1. Predict the output

# # ```python
# try:
#     print("A")
#     x = 10 / 0
#     print("B")
# except ZeroDivisionError:
#     print("C")
# print("D")
# # ```

"""
O/P :
A
C
D

Explaination : 
try block prints 'A' without any issues
at x = 10/0
the program implicitly raises zero division error 
which is handled by except, which then prints 'C'
and after try except block, it prints 'D'
"""