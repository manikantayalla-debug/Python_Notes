# # Question 6 — Understanding Name Mangling

# Observe the following code:

# ```python
# class Mobile:
#     def __init__(self, battery):
#         self.__battery = battery


# m1 = Mobile(80)

# print(m1.__battery)
# print(m1._Mobile__battery)
# ```

# Answer the following:

# 1. Which line causes an error?
# 2. Why does `__battery` cause name mangling?
# 3. What is the internally mangled name of `__battery`?
# 4. Why does `_Mobile__battery` work?
# 5. Does name mangling make an attribute truly private?
# 6. Why should we avoid accessing mangled attributes directly?

# ---

"""
Answers:
1: print(m1.__battery) (this will cause an issue cause we are directly accessing a private memver of object outside the class)
2: because its starts with __ it causes python to interanlly perform name mangling
3: _Mobile__battery
4: Cause during name mangling python converts the attribute name to _classname__attributename and it can be accessed directly.
5: No it dosent, we can access it using _classname__attributename  after name mangling, Even though its not a good practice.
6: Its not a comman practice, and its not how we are supposed to use private attributes.
"""