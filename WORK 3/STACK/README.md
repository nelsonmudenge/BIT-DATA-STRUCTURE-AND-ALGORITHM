# Stack Simulation in Python 🧱

## 📌 Project Overview
This project demonstrates how a **stack data structure** works in Python using practical real-world examples. It includes multiple demonstrations, such as:

1. **MoMo Pay Process Simulation** – Using a stack to manage actions.
2. **University Class Stack Simulation** – Pushing and popping class data.
3. **String Reversal Challenge** – Reversing a string using stack operations.

This project is ideal for beginners who want to understand **LIFO (Last In, First Out)** operations and see how stacks are applied in real-life scenarios.

---

## 📂 Features
- ✅ Implementation of a **custom Stack class**
- ✅ Push and Pop operations with error handling
- ✅ Real-world examples simulating transactions and workflows
- ✅ Full demonstration of stack-based string reversal
- ✅ Neatly formatted output using a `boxed()` printing function

---

## 🧠 Key Concepts
### 1. Stack (LIFO - Last In, First Out)
- The last element added to the stack is the first one removed.
- Example: Stacks of plates, browser history, or undo operations.

---

## ⚙️ How It Works

### 🏦 MoMo Pay Simulation (Practical 1)
Simulates a payment process where each step is **pushed** onto the stack:

```python
momo_stack = Stack()
momo_actions = ["Enter Number", "Enter Amount", "Confirm"]
for act in momo_actions:
    momo_stack.push(act)
```

✅ **Push:** Adds steps to the stack.  
✅ **Pop:** Removes the last step (like going back one screen).

---

### 🏫 University Class Stack (Practical 2)
Simulates classes being pushed and then popped off the stack:

```python
ur_stack = Stack()
ur_classes = ["Class1", "Class2", "Class3"]
for c in ur_classes:
    ur_stack.push(c)

while not ur_stack.is_empty():
    ur_stack.pop()
```

✅ Demonstrates **complete popping** until the stack is empty.

---

### 🔄 Challenge: Reverse a String Using Stack
A classic example of stack usage — reversing `"DATASTRUCTURE"`:

```python
s = "DATASTRUCTURE"
stack_chars = []

# Push each character
for ch in s:
    stack_chars.append(ch)

# Pop all characters to reverse
reversed_chars = []
while stack_chars:
    reversed_chars.append(stack_chars.pop())

reversed_s = "".join(reversed_chars)
```

✅ Output:
```
Original string: "DATASTRUCTURE"
Reversed string: "ERUTCUTSATAD"
```

---

## 📤 Sample Output

```
+------------------------------------------------------------+
|                  MoMo Pay - BEFORE POP (Practical 1)       |
+------------------------------------------------------------+
| Initial stack (bottom -> top):                             |
| 1. Enter Number                                            |
| 2. Enter Amount                                            |
| 3. Confirm  <- top                                         |
+------------------------------------------------------------+

+------------------------------------------------------------+
|                  Challenge - Result                        |
+------------------------------------------------------------+
| Original string: "DATASTRUCTURE"                           |
| Reversed string: "ERUTCUTSATAD"                            |
+------------------------------------------------------------+
```

---

## 🛠️ Requirements
- Python 3.x
- No external libraries required (pure Python implementation)

---

## ▶️ How to Run
1. Clone or download this repository.
2. Save the script as `stack_practical.py`.
3. Run it:
```bash
python stack_practical.py
```

---

## 📚 Learning Outcomes
- Understand **LIFO** (Last In, First Out) principle.
- Learn how stacks work in **real-world applications**.
- See how stacks can solve **string manipulation problems**.
- Implement custom stack classes with `push()`, `pop()`, and `is_empty()` methods.

---

## 👨‍💻 Author
**Mudenge Nelson**  
📍 University of Rwanda - Faculty of Business and Information Technology
