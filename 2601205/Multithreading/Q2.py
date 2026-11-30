# **2. Predict the output:**
# ```python
# import threading

# def show():
#     print("A")

# t = threading.Thread(target=show)
# t.start()
# t.join()
# print("B")
# ```
# Can `B` print before `A`? Explain.


"""
answer: No
O/P:
A
B

Explaination : as there is t.join(), there is synchronization and the main thread will wait for worker thread to complete its execution before continuing its work
"""