# Predict the approximate total waiting time:**
# ```python
import threading
import time

def task1():
    time.sleep(2)

def task2():
    time.sleep(4)

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t2.join()
# ```
# Assuming the tasks are independent and mostly waiting, approximately how long will the program wait for both to finish?

"""
It will ake 4 secs for complete execution as task1 and task2 are two different threads and they are working independtly
"""