### A. Output Prediction

# **1. Predict the output:**
# ```python
# import threading

# def show():
#     print("Worker")

# t = threading.Thread(target=show)
# t.start()
# print("Main")
# ```
# Explain why the order may vary.


""""
O/P:
it can be 'Main' then 'Worker' or 'Worker' then 'Main' as there are two threads and main isn't waiting for worker thread to finish its execution
"""