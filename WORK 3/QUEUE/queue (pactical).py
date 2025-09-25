from collections import deque

def boxed(title, lines):
    
    width = 50
    print("+" + "-"*width + "+")
    print("|" + title.center(width) + "|")
    print("+" + "-"*width + "+")
    for line in lines:
        
        while len(line) > width:
            print("| " + line[:width-2].ljust(width-2) + " |")
            line = line[width-2:]
        print("| " + line.ljust(width-2) + " |")
    print("+" + "-"*width + "+\n")

# Initial Queue
patients = deque(["Patient1", "Patient2", "Patient3", "Patient4", "Patient5", "Patient6"])


for i in range(2):
    patients.popleft()

remaining_client = ["Queue after serving 2 patients:"] + [
    f"{i+1}. {val}" + "" for i, val in enumerate(patients)
]
boxed("The remaining list:  ", remaining_client)



# ---------------- CIRCULAR QUEUE SIMULATION (Buses Kigali → Huye) ----------------

# 8 buses running from Kigali to Huye

# Initial buses in the queue
buses = ["Bus1", "Bus2", "Bus3", "Bus4", "Bus5", "Bus6", "Bus7", "Bus8"]
# print("Initial bus queue:", buses)
Initial_buses =["Queue after 3 Depart"] + [
    f"{i+1}. {val}" + ""
    for i, val in enumerate(buses)
]
boxed("Sample of buses from Kigali to huye :", buses)

# # Step 1: First 3 buses depart from Kigali to Huye
# departed1 = buses.pop(0)  # Bus1 departs
# departed2 = buses.pop(0)  # Bus2 departs
# departed3 = buses.pop(0)  # Bus3 departs
# print("\nAfter first 3 buses depart:")
# print("Departed buses:", departed1, departed2, departed3)
# print("Remaining queue:", buses)

Departed_buses1 = []
for i in range(3):
    departed = Departed_buses1.append(buses.pop(0))
after_3_depart =["Queue after 3 Depart"] + [
    f"{i+1}. {val}" + ""
    for i, val in enumerate(buses)
]
boxed("Departed Buses:", Departed_buses1)
boxed("Remaining Buses:", buses)



for i in range(2):
    departed = buses.append(f"Bus{i+1}")
after_3_depart =["Queue after 3 Depart"] + [
    f"{i+1}. {val}" + ""
    for i, val in enumerate(buses)
]
boxed("After Bus1 and Bus2 return and join the queue:", buses)





Departed_buses2 = []
for i in range(3):
    departed = Departed_buses2.append(buses.pop(0))
after_3_depart =["Queue after 3 Depart"] + [
    f"{i+1}. {val}" + ""
    for i, val in enumerate(buses)
]
boxed("Departed Buses:", Departed_buses2)
boxed("Remaining Buses:", buses)



# ---------------- EXPLANATION ----------------
print("\nExplanation:")
print("A circular queue is used because buses keep looping between Kigali and Huye.")
print("After the last bus departs, the first bus can come back and rejoin the queue.")
print("This ensures continuous operation without manually restarting the queue.")
