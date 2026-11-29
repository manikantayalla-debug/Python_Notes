# ```python
try:
    x = 10
    y = 0
    print(x / y)
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Zero Division")
else:
    print("Success")
finally:
    print("Finished")
# ```

"""
O/P:
Zero Division
Finished

Explaination : 
try block raises ZeroDivisionError implicitly which is caught
by ZeroDivisionError except block which prints 'Zero Division'
then finally block executes and prints 'Finished'
"""