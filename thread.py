#thread1
import threading
import time

def red_signal():
    print("RED - Stop")
    time.sleep(2)

def yellow_signal():
    print("YELLOW - Get Ready")
    time.sleep(2)

def green_signal():
    print("GREEN - Go")
    time.sleep(2)

t1 = threading.Thread(target=red_signal)
t2 = threading.Thread(target=yellow_signal)
t3 = threading.Thread(target=green_signal)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Traffic Signal Simulation Completed")


#Multithreading – Online Food Orders
import threading
import time

def process_order(order):
    print(order, "Order Processing Started")
    time.sleep(1)
    print(order, "Order Prepared Successfully")

t1 = threading.Thread(target=process_order, args=("Pizza",))
t2 = threading.Thread(target=process_order, args=("Burger",))
t3 = threading.Thread(target=process_order, args=("Sandwich",))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
print("All Orders Completed!")

print("All Orders Completed!")print("All Orders Completed!")
