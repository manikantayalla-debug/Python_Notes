import threading

count = 0
lock = threading.Lock()

def counter():
    global count
    for _ in range(50000):
        with lock:
            count+=1


t1 = threading.Thread(target=counter)
t2 = threading.Thread(target=counter)

t1.start()
t2.start()

t1.join()
t2.join()

print(count)
