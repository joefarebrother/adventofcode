from utils import *

cols = "roygbv"

inp = inp_readall().strip()

def col_pos(c):
    assert c in cols
    return cols.index(c)

tot = 0
for cp, cn in windows(mapl(col_pos, "r"+inp), 2):
    tot += (cn-cp-1)%6+1 

print("Part 1:", tot)

inp = Counter(map(col_pos, inp))

tot = 0
cur = col_pos("r")
while inp:
    nx = max(inp, key=lambda x:(x-cur-1)%6+1)
    tot += (nx-cur-1)%6+1
    cur = nx 
    inp[nx] -= 1
    if inp[nx] == 0:
        del inp[nx]

print("Part 2:", tot)