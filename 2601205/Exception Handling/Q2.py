# ### Q2. Predict the output

# ```python
try:
    x = int("50")
    print(x)
except ValueError:
    print("Error")
else:
    print("Success")
finally:
    print("End")
# ```


"""
O/P: 
50
Success
End

Explaination : 
try runs without any issues: which prints '50'
cause there are no issues in try block, else block is executed which prints 'Success' and
finally blick prints 'End'
"""
