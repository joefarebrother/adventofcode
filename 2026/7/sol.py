from utils import *
import sympy

def parse_instr(line):
    m = match(r'(\w+) is at ([+-]?\d+),([+-]?\d+)', line)
    if m:
        return m[0], ("at", P(m[1], m[2]), None )
    m = match(r'(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)', line)
    if m:
        return m[0], ("offset", P(m[1], m[2]), m[3])
    m = match(r'(\w+) is between (\w+) and (\w+)', line)
    if m:
        return m[0], ("between", m[1], m[2])
    assert False, (line)

instrs = dict(map(parse_instr, inp_readlines()))

instrs_pairs = (mapl(parse_instr, inp_readlines()))
instr_lists = defaultdict(list)
for x, ins in instrs_pairs:
    instr_lists[x].append(ins)

referenced = set(a2 for (x,(ty,a1,a2)) in instrs_pairs if ty == "offset" or ty == "between") | set(a1 for (x,(ty,a1,a2)) in instrs_pairs if ty == "between") | set(instr_lists.keys())

@cache
def get_pos(item):
    if len(l:=instr_lists.get(item, [])) != 1:
        raise KeyError(item)
    ty, a1, a2 = l[0]
    if ty == "at":
        return a1 
    elif ty == "offset":
        return a1 + get_pos(a2)
    elif ty == "between":
        return (get_pos(a1) + get_pos(a2))/2 
    else:
        assert False


ans = get_pos("SHOVEL")

print("Part 1:", f"{ans.x},{ans.y}")

vars = {x: sympy.Symbol(x) for x in referenced}

xeqs = []
yeqs = []
for x,(ty,a1,a2) in instrs_pairs:
    try:
        #raise KeyError
        val = get_pos(x)
        expr = val.x, val.y
    except KeyError:
        if ty == "at":
            expr = a1.x, a1.y
        elif ty == "offset":
            expr = a1.x + vars[a2], a1.y + vars[a2]
        elif ty == "between":
            expr = (vars[a1]+vars[a2])/2, (vars[a1]+vars[a2])/2 
        else:
            assert False

    xeqs.append(sympy.Eq(vars[x], expr[0]))
    yeqs.append(sympy.Eq(vars[x], expr[1]))

from sympy.solvers.solveset import linsolve

print(len(vars), len(xeqs))

lvars = list(vars.values())
xsol = linsolve(xeqs, list(vars.values()))
ysol = linsolve(yeqs, list(vars.values()))
# print(xsol, ysol)
for var, x, y in zip(lvars, list(xsol)[0], list(ysol)[0]):
    if var == vars["X"]:
        break

print("Part 2:", f"{x},{y}")

import graphviz

dot = graphviz.Digraph("gr")

for x in referenced:
    label = None
    if x in instr_lists:
        for ty,a1,a2 in instr_lists[x]:
            if ty == "at":
                label = f"{x}at {a1}"
    dot.node(x, label=label)


for x,(ty,a1,a2) in instrs_pairs:
    if ty == "offset":
        dot.edge(x, a2, label=f"offset {a1}")
    if ty == "between":
        dot.edge(x, a1, label="between")
        dot.edge(x, a2, label="between")

# dot.render("2026/7/gr.gv", format="png")