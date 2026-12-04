from utils import *

cols = "roygbv"

inp = inp_readall().strip()

def col_pos(c):
    assert c in cols
    return cols.index(c)

def col_dist(x, y):
    return mod_inc(y-x, 6)

p1 = sum(col_dist(x,y) for (x,y) in windows(mapl(col_pos, "r"+inp), 2))

print("Part 1:", p1)

inp = Counter(map(col_pos, inp))

tot = 0
cur = col_pos("r")
while inp:
    nx = max(inp, key=lambda x:col_dist(cur,x))
    tot += col_dist(cur, nx) + 6*(inp[nx]-1)
    cur = nx
    del inp[nx]

print("Part 2:", tot)