import fileinput
import re
from functools import reduce
from itertools import product

x = [line.strip() for line in fileinput.input()][0]
buttons = re.findall(r"\[(.+?)\]", x)


def press_button(screen, ins):
    if ins[0] == "*":
        res = screen * int(ins[1:])
    elif ins[0] == "/":
        res = screen // int(ins[1:])
    elif "->" in ins:
        res = int(str(screen).replace(*ins.split("->")))
    elif ins == "oct":
        res = int(oct(screen).removeprefix("0o"))
    elif ins == "bksp":
        res = int(str(screen)[:-1] or 0)
    else:
        res = int(f"{screen}{ins}")
    return res if res <= 9999 else screen


solutions_p1 = {reduce(press_button, comb, 0) for comb in product(buttons, repeat=3)}

next_states = {0}
seen = {0}  # all possible numbers
while next_states:
    # press each button once and add any unseen states
    state = next_states.pop()
    next_states |= {press_button(state, ins) for ins in buttons} - seen
    seen |= next_states

print(f"part 1: {sum(solutions_p1)}")
print(f"part 2: {sum(seen)}")
