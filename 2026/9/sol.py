from utils import *

gr = Grid(0, default="#")

neighbours_for_char = {
    "|": {Dirs.U, Dirs.D},
    "-": {Dirs.L, Dirs.R},
    "F": {Dirs.R, Dirs.D},
    "J": {Dirs.U, Dirs.L},
    "L": {Dirs.U, Dirs.R},
    "7": {Dirs.L, Dirs.D},
}

def blocked_from_dir(p, dir, gr):
    np = p + dir 
    
    c = gr[np]
    if c == "#":
        return True 

    if c in neighbours_for_char and -dir not in neighbours_for_char[c]:
        return True 

    return False 

def required_connection_in_dir(p, dir, gr):
    np = p + dir 
    return -dir in neighbours_for_char.get(gr[np], [])

def char_for_neighbours(neighbours):
    for c, ns in neighbours_for_char.items():
        if ns == neighbours:
            return c 
    return None 

def determine(gr):
    changed = False 
    for p, c in gr.items():
        if c == ".":
            blk = set(d for d in neighbours(0) if blocked_from_dir(p, d, gr))
            req = set(d for d in neighbours(0) if required_connection_in_dir(p,d,gr))

            assert len(req) <= 2 
            assert len(blk) <= 2 

            if len(req) == 2:
                gr[p] = char_for_neighbours(req)
                changed = True 
                continue 

            
            if len(blk) == 2:
                gr[p] = char_for_neighbours(set(neighbours(0))-blk)
                changed = True 
                continue 
    return changed 

changed = True 
while changed:
    changed = determine(gr)

"""
| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print. 
"""

costs = dict(zip("|-F7LJ", [2,3,5,7,11,13]))

ans = sum(costs.get(c,0) * (1 + p.y + 1000*p.x) for p,c in gr.items())

print("Part 1:", ans)

loops = DisjointSets(p for p, c in gr.items() if c != "#")

def connect(p, gr, loops: DisjointSets):
    ns = neighbours_for_char.get(gr[p], [])
    for d in ns:
        loops.union(p, p+d)

def blocked_from_dir_considering_loops(p, dir, gr, loops: DisjointSets):
    np = p + dir 
    
    c = gr[np]
    if c == "#":
        return True 

    if c in neighbours_for_char and -dir not in neighbours_for_char[c]:
        return True 

    if gr[np] == "." and loops.find_rep(p) == loops.find_rep(np) and loops.num_uniq != 1:
        return True
    
    return False 

def determine_with_loops(gr, loops):
    changed = False 
    for p, c in gr.items():
        if c == ".":
            blk = set(d for d in neighbours(0) if blocked_from_dir_considering_loops(p, d, gr, loops))
            req = set(d for d in neighbours(0) if required_connection_in_dir(p,d,gr))

            assert len(req) <= 2 
            # if len(blk) > 2: # 
            #     blk = set(d for d in neighbours(0) if blocked_from_dir(p, d, gr))
            assert len(blk) <= 2, (p, c, blk, req, loops.num_uniq)

            if len(req) == 2:
                gr[p] = char_for_neighbours(req)
                connect(p, gr, loops)
                changed = True 
                continue 

            
            if len(blk) == 2:
                gr[p] = char_for_neighbours(set(neighbours(0))-blk)
                connect(p, gr, loops)
                changed = True 
                continue 
    return changed 

for p in gr:
    connect(p, gr, loops)

changed = True 
while changed:
    try:
        changed = determine_with_loops(gr, loops)
    except:
        gr.draw()
        raise

gr.draw()
assert loops.num_uniq == 1, (loops.uniq_sets(), len(loops.uniq_sets()), loops.num_uniq, mapl(len, loops.uniq_sets()))

ans = sum(costs.get(c,0) * (1 + p.y + 1000*p.x) for p,c in gr.items())

print("Part 2:", ans)