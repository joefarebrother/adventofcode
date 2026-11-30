from utils import *

g = Grid(0, default=Dirs.tL)

start = IVec2(g.width//2, g.height//2)
g.draw()
print(start)

curp = start
curd = Dirs.U 
print(curd, Dirs.tL, Dirs.tR)

curp = complex(curp)
curd = complex(curd)

g_flat = defaultdict(lambda: Dirs.tL)

for p, v in g.items():
    g_flat[p] = Dirs.tR if v == "#" else Dirs.tL # represent grid positions as which way they  make you turn. infected turns right, clean turns left

g_gr = g
g = g_flat

infects= 0
def step(part=2):
    global curp, curd, infects
    curd *= g[curp] 
    g[curp] *= (Dirs.tR if part==2 else -1)
    if g[curp] == Dirs.tR:
        infects += 1
    curp += curd 

repsp1 = 10000
repsp2 = 10000000
for s in range(repsp2):
    step(part=2)
    if s < 20:
        print(s+1, curp, curd)
        #g.draw(symbols={Dirs.tR: "#", 1: "w", Dirs.tL: ".", 1: "f"})
    if s+1 in [100]:
        #g.draw(symbols={Dirs.tR: "#", 1: "w", Dirs.tL: ".", -1: "f"})
        print(s+1, infects) 

print("Part 2: ", infects) 