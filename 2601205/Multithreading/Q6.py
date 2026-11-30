#imported time and threading modules
import threading
import time

#a funciton which accepts name and roll_no and displays them
def display_student(name,roll_number):
    print(f"Students name : {name}\nRoll_number : {roll_number}")


#Created a thread which will target display_student() and passing arugments through args and passing values in it via a tuple
t1 = threading.Thread(target=display_student,args=('Manikanta',2000))
#starting execution
t1.start()
# join makes Synchronization happen (main thread will wait till worker threads complete exection
t1.join()