from utils import *

gr = {}
for l in inp_readlines():
    i,o = l.split(": ")
    gr[i] = o.split()

@cache
def paths(fr):
    if fr == "out":
        return 1 
    return sum(paths(n) for n in gr[fr])

if "you" in gr:
    print("Part 1:", paths("you"))

@cache
def paths2(np):
    n, dac, fft = np 
    if n == "out":
        return 1 if fft and dac else 0
    if n == "dac":
        if dac:
            return 0
        dac = True 
    if n == "fft":
        if fft:
            return 0
        fft = True  
    return sum(paths2((nn,dac,fft)) for nn in gr[n])

print("Part 2:", paths2(("svr",False,False)))