import array


class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()
    def is_empty(self):
        return len(self.items) == 0
    def __repr__(self):
        return repr(self.items)

def boxed(title, lines):
    
    width = 60
    print("+" + "-"*width + "+")
    print("|" + title.center(width) + "|")
    print("+" + "-"*width + "+")
    for line in lines:
        
        while len(line) > width:
            print("| " + line[:width-2].ljust(width-2) + " |")
            line = line[width-2:]
        print("| " + line.ljust(width-2) + " |")
    print("+" + "-"*width + "+\n")


momo_stack = Stack()
momo_actions = ["Enter Number", "Enter Amount", "Confirm"]
for act in momo_actions:
    momo_stack.push(act)

before_lines = ["Initial stack (bottom -> top):"] + [
    f"{i+1}. {val}" + ("  <- top" if i == len(momo_stack.items)-1 else "")
    for i, val in enumerate(momo_stack.items)
]
boxed("MoMo Pay - BEFORE POP (Practical 1)", before_lines)


popped_one = momo_stack.pop()
after_lines = [
    f"Popped item: {popped_one}",
    "",
    "Remaining stack (bottom -> top):"
] + [
    f"{i+1}. {val}" + ("  <- top" if i == len(momo_stack.items)-1 else "")
    for i, val in enumerate(momo_stack.items)
]
boxed("MoMo Pay - AFTER POP (Practical 1)", after_lines)


ur_stack = Stack()
ur_classes = ["Class1", "Class2", "Class3"]
for c in ur_classes:
    ur_stack.push(c)

boxed("UR - BEFORE POPS (Practical 2)", ["Initial stack (bottom -> top):"] + [
    f"{i+1}. {val}" + ("  <- top" if i == len(ur_stack.items)-1 else "")
    for i, val in enumerate(ur_stack.items)
])


popped_sequence = []
while not ur_stack.is_empty():
    popped_sequence.append(ur_stack.pop())

after_pop_all_lines = [
    "Popped sequence (order of pops):",
] + [f"{i+1}. {val}" for i, val in enumerate(popped_sequence)] + [
    "",
    "Remaining stack: (empty)",
    repr(ur_stack.items)
]
boxed("UR - AFTER POP ALL (Practical 2)", after_pop_all_lines)

# Challenge: Reverse "DATASTRUCTURE" using a stack

s = "DATASTRUCTURE"
stack_chars = []
for ch in s:
    stack_chars.append(ch)   # push each character

push_lines = ["Stack after pushing characters (bottom -> top):"] + [
    f"{i+1}. {val}" + ("  <- top" if i == len(stack_chars)-1 else "")
    for i, val in enumerate(stack_chars)
]
boxed("Challenge - Stack After Pushes", push_lines)

# Pop to build reversed string
reversed_chars = []
while stack_chars:
    reversed_chars.append(stack_chars.pop())

reversed_s = "".join(reversed_chars)
boxed("Challenge - Result", [
    f'Original string: "{s}"',
    f'Reversed string: "{reversed_s}"'
])
