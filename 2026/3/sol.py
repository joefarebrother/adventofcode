from utils import *

g = Grid(0)

pts: set[P] = set(p for p in g if g[p] == "#")
sz = max(g.width, g.height)

print(pts)

def squares_from(tl):
    msiz = min(g.width-tl.x, g.height-tl.y)
    r = sum(1 for d in range(1,msiz) if all(p in pts for p in [tl+(0,d),tl+(d,0),tl+(d,d)]))
    return r

print("Part 1:", sum(map(squares_from, pts))) 

def rot_squares_from(tl):
    check = [p for p in pts if p.x >= tl.x and p.y > tl.y]
    def has_sq(tr):
        off= tr-tl 
        check = (tl+off*Dirs.tR, tr+off*Dirs.tR) 
        return check[0] in pts and check[1] in pts 
    r = sum(1 for q in check if has_sq(q))
    return r

print("Part 2:", sum(map(rot_squares_from, pts)))