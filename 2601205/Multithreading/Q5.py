#imported time and threading modules
import time 
import threading

#func1 to to print a msg sleep for 2 secs and print a completion msg
def task1():
    print("Task 1 started...")
    time.sleep(2)
    print("Task 1 completed.")

#func2 to to print a msg sleep for 2 secs and print a completion msg
def task2():
    print("Task 2 started...")
    time.sleep(2)
    print("Task 2 completed.")


#start time before thread creation as it will also count overhead time
start_time = time.perf_counter()
t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)
#starting execution
t1.start()
t2.start()
#Synchronization (main thread will wait till worker threads complete exection)
t1.join()
t2.join()
#end time for getting time after execution of functions
end_time = time.perf_counter()

#Printing total time which will be endtime - starttime
print(f"Total time : {end_time - start_time:.2f} secs")
