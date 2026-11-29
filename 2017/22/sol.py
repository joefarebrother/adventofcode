from utils import *

g = Grid(0, default=".")

start = IVec2(g.width//2, g.height//2)
g.draw()
print(start)

curp = start
curd = Dirs.U 
print(curd, Dirs.tL, Dirs.tR)

infects= 0
def step2():
    global curp, curd, infects
    if g[curp] == "." :
        curd *= Dirs.tL 
        g[curp] = "w"
    elif g[curp] == "w":
        g[curp] = "#"
        infects += 1
    elif g[curp] == "#":
        curd *= Dirs.tR 
        g[curp] = "f"
    elif g[curp] == "f":
        curd *= -1
        g[curp] = "."
    else:
        raise Exception(g[curp])
    curp += curd 

for s in range(10000000):
    step2()
    if s < 20:
        print(s+1, curp, curd)
        g.draw()
    if s+1 in [100]:
        g.draw()
        print(s+1, infects) 

print("Part 2: ", infects) 