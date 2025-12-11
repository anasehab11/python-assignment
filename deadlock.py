import threading
import time 

r1 = threading.Lock()
r2 = threading.Lock()

def thread_1():
    with r1 :
        print("thread 1 aquire r1")
        time.sleep(1)
        print("thread 2 aquire r2")
    with r2 :
        print("thread 1 aquire r2")

def thread_2(): 
    with r2 :
        print("thread 1 aquire r1")
        time.sleep(1)
        print("thread 2 aquire r2")
    with r1 :
        print("thread 1 aquire r2")

a = threading.Thread(target = thread_1)
b = threading.Thread(target = thread_2)

a.start()
b.start()