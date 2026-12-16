import itertools
import math


def sub_operation(op, disp):
    op = op.strip("[]")
    left, right = op.split("->")
    return disp.replace(left, right)


with open("../test.txt", "r") as data:
    buttons = data.readline().strip().split(" ")

operations = {
    "single_digit": lambda op, disp: (
        disp + op.strip("[]") if disp != "0" and disp != "" else op.strip("[]")
    ),
    "multiply": lambda op, disp: (
        str(int(disp) * int(op.strip("[*]"))) if disp != "" and int(disp) > 0 else "0"
    ),
    "divide": lambda op, disp: (
        str(math.floor(int(disp) / int(op.strip("[/]"))))
        if disp != "" and int(disp) > 0
        else "0"
    ),
    "substitute": lambda op, disp: sub_operation(op, disp),
    "oct": lambda disp: oct(int(disp)).split("o")[-1],
    "bksp": lambda disp: (
        disp[:-1] if disp != "" and disp != "0" and int(disp) > 9 else "0"
    ),
}

button_sequences = set()
ans = set()

for i in range(4):
    for combo in itertools.product(buttons, repeat=i):
        sequence = tuple(combo)
        button_sequences.add(sequence)

for seq in button_sequences:
    disp = "0"
    for op in seq:
        if "*" in op:
            temp = operations["multiply"](op, disp)
            if len(temp) < 5:
                disp = temp
        elif "/" in op:
            temp = operations["divide"](op, disp)
            if len(temp) < 5:
                disp = temp
        elif "->" in op:
            temp = operations["substitute"](op, disp)
            if len(temp) < 5:
                disp = temp
        elif "oct" in op:
            temp = operations["oct"](disp)
            if len(temp) < 5:
                disp = temp
        elif "bksp" in op:
            temp = operations["bksp"](disp)
            if len(temp) < 5:
                disp = temp
        else:
            temp = operations["single_digit"](op, disp)
            if len(temp) < 5:
                disp = temp
    print(f"{seq} adding {disp} to the set")
    ans.add(int(disp))
print(f"The total is {sum(ans)}")
