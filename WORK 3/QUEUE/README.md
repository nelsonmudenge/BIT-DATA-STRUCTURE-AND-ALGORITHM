# Queue Simulation in Python 🚀

## 📌 Project Overview
This project demonstrates how **queues** and **circular queues** work in Python using a simple simulation. It covers two real-world scenarios:

1. **Patient Queue Simulation:** Managing patients in a clinic waiting line.
2. **Circular Queue Simulation:** Modeling buses traveling between **Kigali** and **Huye** where buses continuously depart and return.

The project is designed to help beginners understand how to **enqueue**, **dequeue**, and manage **cyclic operations** using Python’s `deque` and list data structures.

---

## 📂 Features
- ✅ Demonstrates a **basic queue** using `collections.deque`
- ✅ Simulates **removal of served patients**
- ✅ Implements a **circular queue** concept with buses departing and rejoining the line
- ✅ Explains queue behavior in real-life applications
- ✅ Uses a neat `boxed()` function for formatted console output

---

## 🧠 Concepts Covered
### 1. Queue (FIFO - First In, First Out)
- Items are processed in the order they arrive.
- Example: Patients in a clinic — the first patient to arrive is served first.

### 2. Circular Queue
- When the queue reaches the end, it loops back to the beginning.
- Example: Buses departing from Kigali → Huye and returning to rejoin the queue.

---

## ⚙️ How It Works

### 🩺 Patient Queue Simulation
```python
patients = deque(["Patient1", "Patient2", "Patient3", "Patient4", "Patient5", "Patient6"])

# Serve first 2 patients
for i in range(2):
    patients.popleft()
```
✅ Output shows the remaining patients after serving two.

---

### 🚌 Circular Queue Simulation
```python
buses = ["Bus1", "Bus2", "Bus3", "Bus4", "Bus5", "Bus6", "Bus7", "Bus8"]

# 3 buses depart
for i in range(3):
    departed = buses.pop(0)

# Buses return and rejoin
for i in range(2):
    buses.append(f"Bus{i+1}")
```
✅ Demonstrates buses continuously **departing and rejoining** the queue — illustrating a **circular queue**.

---

## 📤 Output Example
```
+--------------------------------------------------+
|           The remaining list:                    |
+--------------------------------------------------+
| Queue after serving 2 patients:                 |
| 1. Patient3                                     |
| 2. Patient4                                     |
| 3. Patient5                                     |
| 4. Patient6                                     |
+--------------------------------------------------+

Explanation:
A circular queue is used because buses keep looping between Kigali and Huye.
After the last bus departs, the first bus can come back and rejoin the queue.
This ensures continuous operation without manually restarting the queue.
```

---

## 🛠️ Requirements
- Python 3.x
- No external libraries required (uses built-in `collections` module)

---

## ▶️ How to Run
1. Clone or download this repository.
2. Save the script as `queue_simulation.py`.
3. Run the program:
```bash
python queue_simulation.py
```

---

## 📚 Learning Outcomes
- Understand the **FIFO** principle in queues.
- Learn how **circular queues** work in continuous processes.
- Get practical experience with Python’s `deque` and list operations.
- See how queues apply to **real-world systems** like hospitals and transport.

---

## 👨‍💻 Author
**Mudenge Nelson**  
📍 University of Rwanda - Faculty of Business and Information Technology
