from utils import *

start = Grid(""".#.
..#
###
""".split("\n"))

start.draw()
print(dict(start.items()))

def step(g: Grid):
    if g.height % 2 == 0:
        # print("=== EVEN ===")
        res = Grid()
        for x in range(0,g.width,2):
            for y in range(0,g.width,2):
                sub = g.get_rect((x,y), Rectangle((0,0),(1,1)))
                assert len(sub) == 4
                enhance(res,sub, ((x//2*3),(y//2*3))) 
    else:
        # print("=== ODD ===")
        res = Grid()
        for x in range(0,g.width,3):
            for y in range(0,g.width,3):
                sub = Grid()
                sub = g.get_rect((x,y), Rectangle((0,0), (2,2)))
                assert len(sub) == 9, sub
                enhance(res,sub, ((x//3*4),(y//3*4))) 

    assert None not in list(res.values()) 
    return res

def get_in_ori(tile, ori, pos, size):
    cent = (size-1)*(0.5+0.5j)
    #tile.draw()
    
    #print(ori, pos, size, cent, (complex(pos)-cent)*ori.inv()+cent, tile[(complex(pos)-cent)*ori.inv()+cent])
    return tile[(complex(pos)-cent)*ori.inv()+cent]

def flip(sub, ori):
    # sub.draw()
    # print(ori)
    res = ""
    for dp in sub.bounding_box:
        if dp.x == 0:
            res += "/"
        res += get_in_ori(sub, ori, dp, sub.width)
        
    #print(res)
    return res[1:]

rules = {}
for r in inp_readlines():
    r,v = r.split(" => ")
    r = Grid(r.split("/"))
    for ori in d8:
        rules[flip(r,ori)] = v

test = False
def enhance(res, sub, p):
    global test
    # sub.draw()
    #print(p, res.width, sub.width)
    #print(sorted(sub.items()))
    new = rules[flip(sub,e)]
    newg = Grid(new.split("/"))
    res.set_rect(p,newg, no_overwrite=True)

g = start
for i in range(5):
    g = step(g)
    print("=== step", i)
    
    # g.draw()
assert(str(g.values()).count("#") == 208, str(g.values()).count("#"))

start1 = {flip(start, e): 1}

def step_smart(g):
    res = Counter()
    for (sub, amt) in g.items():
        gr = Grid(sub.split("/"))
        ngr = step(gr)
        if ngr.width < 9:
            res[flip(ngr,e)] += amt 
        else:
            assert ngr.width == 9
            for p in Rectangle((0,0),(2,2)):
                sub = ngr.get_rect(p*3, Rectangle((0,0),(2,2)))
                #print(sorted(sub.items()))
                res[flip(sub,e)] += amt
    return res


test = False

g = start1
for i in range(18):
    print(g)
    g = step_smart(g)
    if (i == 4):
        print([(amt, s, s.count("#")) for (s,amt) in g.items()])
        assert (x := sum(amt*s.count("#") for (s,amt) in g.items())) == 208, x


t = 0
for s,amt in g.items():
    t += amt*s.count("#")

print("Part 2:", t)