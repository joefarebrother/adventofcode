from utils import *

gr = defaultdict(list)

for l in inp_readlines():
    l = ints_in(l)
    x,xs = l[0], l[1:]
    for y in xs:
        gr[x].append(y)
        gr[y].append(x)

corners = [x for x,ys in gr.items() if len(ys) == 2]

assert(len(corners) == 4)

node_positions = {}

top = corners[0]

def next_in_row(node):
    neighbors_not_in_grid = [x for x in gr[node] if x not in node_positions]

    """
    
    xxxx
    xNao - want to select a over b. a's neighbours are N, 1-2 os, maybe x (0 only in case b doesnt exist (N on bottom row))
    oboo                            b's neighbours are N, 2-3 os, never x
             - a only has no x when not top row, in which case b has 2-3 os (2 in case on left edge)

    """

    assert len(neighbors_not_in_grid) in [1,2]

    if len(neighbors_not_in_grid) == 1:
        return neighbors_not_in_grid[0]

    for n in neighbors_not_in_grid:
        if any(x in node_positions and x != node for x in gr[n]):
            return n 
    # no x -> N is on top row. select a also on top row 
    for n in neighbors_not_in_grid:
        if len(gr[n]) in [2,3]:
            return n # when N(node) is top corner, can select either - this is fine 

    assert False, (node, neighbors_not_in_grid, node_positions)

def assign_row_and_get_next_row(node, pos):
    orig_len = len(gr[node])
    orig_pos = pos
    orig_node = node
    assert orig_len in [2,3], (node, pos, orig_len, node_positions)
    node_positions[node] = pos 

    while True:
        node = next_in_row(node)
        assert node not in node_positions
        pos += Dirs.R 
        node_positions[node] = pos 
        if len(gr[node]) == orig_len:
            break 

    nxt_row_cand = [n for n in gr[orig_node] if n not in node_positions]
    if not nxt_row_cand:
        return None, None 

    printx(node_positions, orig_node, orig_pos)
    return only(nxt_row_cand), orig_pos+Dirs.D

def build_grid(top):
    pos = P(0,0)
    node = top 

    while node is not None:
        node, pos = assign_row_and_get_next_row(node, pos)

    grid = Grid()
    for n,p in node_positions.items():
        grid[p] = n 

    return grid 

grid = build_grid(top)

print(node_positions)

assert(grid.width == grid.height and grid.width%2 == 1)

print("Part 1:", grid[(grid.width//2, grid.height//2)])

real_coords = {1: (11,20),2:(10,22),3:(12,20)} if is_ex else {1:(47,30),2:(29,59), 3:(56,35)}

# need to map my coords onto real coords

for ori in d8:
    idx1_trans = node_positions[1] * ori 
    offset = real_coords[1] - idx1_trans 

    if all(node_positions[n] * ori + offset == c for n,c in real_coords.items()):
        ans = node_positions[7 if is_ex else 2026] * ori + offset
        print("Part 2:", f"{ans.x},{ans.y}")
        break 
else:
    assert False