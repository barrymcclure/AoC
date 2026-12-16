import math
from collections import deque

with open("../input.txt", "r") as data:
    buttons = data.readline().strip().split(" ")


# operations
def sub_operation(op, disp):
    op = op.strip("[]")
    left, right = op.split("->")
    return str(disp).replace(left, right)


single_digit = lambda op, disp: (
    str(disp) + op.strip("[]") if disp != "0" and disp != "" else op.strip("[]")
)
multiply = lambda op, disp: (
    str(int(disp) * int(op.strip("[*]"))) if disp != "" and int(disp) > 0 else "0"
)
divide = lambda op, disp: (
    str(math.floor(int(disp) / int(op.strip("[/]"))))
    if str(disp) != "" and disp > 0
    else "0"
)
substitute = lambda op, disp: sub_operation(op, disp)
btn_oct = lambda disp: oct(disp).split("o")[-1]
bksp = lambda disp: (
    str(disp)[:-1] if str(disp) != "" and str(disp) != "0" and disp > 9 else "0"
)


def execute_button(btn, value):
    if "*" in btn:
        return multiply(btn, value)
    elif "/" in btn:
        return divide(btn, value)
    elif "->" in btn:
        return substitute(btn, value)
    elif "oct" in btn:
        return btn_oct(value)
    elif "bksp" in btn:
        return bksp(value)
    else:
        return single_digit(btn, value)


button_sequences = set()
ans = set()

# attempt one was combinations and just running them... that was taking waaayyy too long.
# The proper way to do this is to treat the buttons as nodes, and use BFS (breadth first search)

reachable = {0: 0}
queue = deque([(0, 0)])
while queue:
    value, presses = queue.popleft()
    for button in buttons:
        nxt = int(execute_button(button, value))

        if nxt < 0 or nxt > 9999 or nxt in reachable:
            continue
        reachable[nxt] = presses + 1
        queue.append((nxt, presses + 1))
ans = sum(reachable.keys())
print(f"The total is {ans}")
