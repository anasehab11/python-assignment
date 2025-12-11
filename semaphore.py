import threading
import time

rec = threading.semaphore(1)

def enter_exam(n) :
    print(f"patient {n} is waiting for his turn")
    rec.aquire()
    print(f"patient {n} is waiting in the examroom")
    time.sleep(1)
    print(f"patient {n} is out of the examroom")
    rec.release()

patients = []
for i in range(10):
    patient = threading.Thread(target=enter_exam,args=(i,))
    patients.append(patient)
    patient.start    