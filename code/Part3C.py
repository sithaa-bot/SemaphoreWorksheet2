from threading import Semaphore, Thread

# Shared variable
counter = 10

# Semaphores to coordinate reading phase
semA = Semaphore(0)
semB = Semaphore(0)

# Lock for protecting print statements (optional, for clean output)
from threading import Lock
print_lock = Lock()

def ProcessA():
    global counter
    with print_lock:
        print("[A] Loading counter...")
    r0 = counter
    semA.release()  # Signal B that A has read
    semB.acquire()  # Wait for B to read
    r0 += 1         # ADDC(R0,1,R0)
    with print_lock:
        print("[A] Storing", r0)
    counter = r0

def ProcessB():
    global counter
    with print_lock:
        print("[B] Loading counter...")
    r0 = counter
    semB.release()  # Signal A that B has read
    semA.acquire()  # Wait for A to read
    r0 += 2         # ADDC(R0,2,R0)
    with print_lock:
        print("[B] Storing", r0)
    counter = r0

# Create threads
threadA = Thread(target=ProcessA)
threadB = Thread(target=ProcessB)

# Start threads
threadA.start()
threadB.start()

# Wait for both to finish
threadA.join()
threadB.join()

# Final value of counter
print("\nFinal value of counter:", counter)
