import threading
import time

# Shared resource
counter = 10

# --- Scenario B: Forcing the final value to be 12 ---

print("--- Running Scenario B: Forcing the result to be 12 ---")

# Semaphores for scenario B
# a_finished_loading: To signal that Process A has loaded the initial value.
# b_finished_storing: To ensure A waits for B to store its value last.
a_finished_loading = threading.Semaphore(0)
b_finished_storing = threading.Semaphore(0)

# Reset counter for this scenario
counter = 10

def process_a_scenario_b():
    """
    Process A loads first, stores its result, but its work will be overwritten.
    """
    global counter
    
    # 1. A loads the initial value
    print("A (B): Loading counter value:", counter)
    local_a = counter
    
    # 2. A signals that it has finished loading
    print("A (B): Signaling that I have loaded.")
    a_finished_loading.release()
    
    # 3. A does its addition
    local_a += 1
    print("A (B): My local value is now", local_a)
    
    # 4. A stores its result (this will be overwritten)
    print("A (B): Storing 11 back to counter.")
    counter = local_a
    
    # 5. A waits for B to finish its work completely
    print("A (B): Waiting for B to finish...")
    b_finished_storing.acquire()
    print("A (B): A is finished.")


def process_b_scenario_b():
    """
    Process B waits for A to load, then does its work and stores last.
    """
    global counter
    
    # 1. B waits for A to load the initial value
    print("B (B): Waiting for A to load...")
    a_finished_loading.acquire()
    
    # 2. B now loads the same initial value
    print("B (B): Loading counter value:", counter)
    local_b = counter
    
    # 3. B does its addition
    local_b += 2
    print("B (B): My local value is now", local_b)
    
    # 4. B stores its result LAST, overwriting A's work
    print("B (B): Storing 12 back to counter.")
    counter = local_b
    
    # 5. B signals that it is completely done
    print("B (B): Signaling that I am finished.")
    b_finished_storing.release()
    print("B (B): B is finished.")


# Create and run threads for Scenario B
t_a_b = threading.Thread(target=process_a_scenario_b)
t_b_b = threading.Thread(target=process_b_scenario_b)

t_a_b.start()
t_b_b.start()

t_a_b.join()
t_b_b.join()

print(f"\nFinal counter for Scenario B: {counter}\n")
print("-" * 50)


# --- Scenario C: Forcing the final value to be NOT 13 ---

print("\n--- Running Scenario C: Forcing a race condition (result is NOT 13) ---")

# Semaphores for scenario C
# a_has_loaded / b_has_loaded: To ensure both processes load before either stores.
a_has_loaded = threading.Semaphore(0)
b_has_loaded = threading.Semaphore(0)

# Reset counter for this scenario
counter = 10

def process_a_scenario_c():
    """
    Process A loads, waits for B to load, then stores.
    """
    global counter
    
    print("A (C): Loading counter value:", counter)
    local_a = counter
    
    print("A (C): Signaling that I have loaded.")
    a_has_loaded.release()
    
    print("A (C): Waiting for B to load...")
    b_has_loaded.acquire()
    
    print("A (C): B has loaded, I can proceed.")
    local_a += 1
    
    # Artificial delay to make the race condition more obvious
    time.sleep(0.1) 
    
    print("A (C): Storing my result", local_a)
    counter = local_a
    print("A (C): Finished.")


def process_b_scenario_c():
    """
    Process B loads, waits for A to load, then stores.
    """
    global counter
    
    print("B (C): Loading counter value:", counter)
    local_b = counter
    
    print("B (C): Signaling that I have loaded.")
    b_has_loaded.release()
    
    print("B (C): Waiting for A to load...")
    a_has_loaded.acquire()
    
    print("B (C): A has loaded, I can proceed.")
    local_b += 2
    
    print("B (C): Storing my result", local_b)
    counter = local_b
    print("B (C): Finished.")


# Create and run threads for Scenario C
t_a_c = threading.Thread(target=process_a_scenario_c)
t_b_c = threading.Thread(target=process_b_scenario_c)

t_a_c.start()
t_b_c.start()

t_a_c.join()
t_b_c.join()

print(f"\nFinal counter for Scenario C: {counter}")
print("Note: The result is 11 or 12 depending on which process stores last, but it's never 13.")

