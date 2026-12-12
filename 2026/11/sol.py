from utils import *

acc = 2026 
for line in inp_readlines():
    if "if" in line:
        line += " else acc"
    exec(line)

print("Part 1:", acc)

instrs = inp_readlines()

poss_accs = IntervalSet((2026,2026))

def rev_instr(instr, poss_accs):
    if "if" not in instr:
        _ac, _eq, arg1, op, arg2 = instr.strip().split()
        if op == "+":
            arg = int(arg1) if arg1 != "acc" else arg2 
            return poss_accs.shift(-int(arg))
        elif op == "-":
            if arg1 == "acc":
                return poss_accs.shift(int(arg2))
            else:
                return poss_accs.negate().shift(int(arg1))
        else:
            assert False 
    else:
        binstr, cond = instr.split("if")
        _acc, cond, arg = cond.strip().split()

        if cond == "<": 
            affected = Interval(-math.inf, int(arg)-1)
            unchanged = Interval(int(arg), math.inf)
        elif cond == ">":
            affected = Interval(int(arg)+1, math.inf)
            unchanged = Interval(-math.inf, int(arg))

        return (poss_accs & unchanged) | (rev_instr(binstr, poss_accs) & affected)

for instr in instrs[::-1]:
    poss_accs = rev_instr(instr, poss_accs)

print("Part 2:", len(poss_accs))  