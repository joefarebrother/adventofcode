from utils import *

buttons = inp_readall().split()

def apply_button(val:int, but):
    but = but[1:-1] 
    if but == "oct":
        return int(oct(val)[2:])
    elif but == "bksp":
        return val//10 
    elif but[0] == "*":
        return val*int(but[1:])
    elif but[0] == "/":
        return val//int(but[1:])
    else:
        try:
            return val*10 + int(but)
        except ValueError:
            return int(str(val).replace(but[0],but[-1]))

def apply_buttons(butts):
    val = 0 
    for but in butts:
        val = apply_button(val, but)
    return val

poss = set()
for l in range(4):
    poss |= set(map(apply_buttons, it.product(buttons, repeat=l)))

print(poss)
print("Part 1:", sum(poss))

poss = {0}

while True:
    nposs = set(poss)
    changed = False 
    for p in poss:
        for b in buttons:
            np = apply_button(p, b)
            if np <= 9999 and np not in nposs:
                nposs.add(np)
                changed = True 
    poss = nposs
    if not changed:
        break 

print("Part 2:", sum(poss))