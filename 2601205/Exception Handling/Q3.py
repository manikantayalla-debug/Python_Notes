# ### Q3. Predict the output

# # ```python
# try:
#     x = int("abc")
#     print("A")
# except ValueError:
#     print("B")
# else:
#     print("C")
# finally:
#     print("D")


"""
O/P:
B
D

Explaination : 
inside try block x = int("abc") 
raises value error exception implicitly which is caught by except value error which prints 'B'
and finally prints 'D'
"""

