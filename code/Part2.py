from threading import Semaphore, Thread

# Initial values of semaphores
a = Semaphore(1)
b = Semaphore(0)
c = Semaphore(0)

# Number of times to repeat the word "HELLO"
num_rounds = 5

def Process1():
    global a, b
    for _ in range(num_rounds):
        a.acquire()
        print("H")
        print("E")
        b.release()
        b.release()

def Process2():
    global b, c
    for _ in range(num_rounds * 2):  # because 'L' appears twice
        b.acquire()
        print("L")
        c.release()

def Process3():
    global c, a
    for _ in range(num_rounds):
        c.acquire()
        c.acquire()
        print("O")
        a.release()  # reset for next round

# Create and start three threads for each process
Thread(target=Process1).start()
Thread(target=Process2).start()
Thread(target=Process3).start()
