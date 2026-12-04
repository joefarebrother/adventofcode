from utils import *

def matches(srch_mut, ys):
    for (i,(x,y)) in enumerate(zip(srch_mut, ys)):
        if x == y or y == "?":
            continue 
        if x == "?":
            srch_mut[i] = y 
            continue 
        return False 
    return True

def match_len(xs,n):
    srch = list(xs[:n])
    return all(matches(srch, ys) for ys in chunks(xs,n, exact=False))

def req_len(xs):
    for i in irange(1,len(xs)):
        if match_len(xs, i):
            return i 

print("Part 1:", sum(map(req_len, inp_readlines())))
print("Part 2:", req_len(inp_readall().replace("\n",""))) 