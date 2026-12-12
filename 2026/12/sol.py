from utils import *

rooms_raw = inp_readall().split("\n\n\n")

rooms = {} 

for r in rooms_raw:
    title, rec, mund = r.split("\n\n")

    (title,) = match(r'Room "(.)":', title, ints=False)
    rec = Grid(rec.splitlines())
    mund = Grid(mund.splitlines())

    rooms[title] = (rec, mund)

room_h = rooms["T"][0].height 
room_w = rooms["T"][0].width

print(rooms)

 
def grid_edges(grid: Grid):
    res = {}
    bb = grid.bounding_box
    for x in bb.xrange():
        res[(x,bb.miny)] = EdgePos(Dirs.U,(x,))
        res[(x,bb.maxy)] = EdgePos(Dirs.D,(x,))
    for y in bb.yrange():
        res[(bb.minx,y)] = EdgePos(Dirs.L,(y,))
        res[(bb.maxx,y)] = EdgePos(Dirs.R,(y,))

    return res 

# edge pos: direction, tuple(edge indicies)

@dataclass(frozen=True)
class EdgePos: 
    dir: complex 
    indicies: tuple[int]

@dataclass(frozen=True)
class RecPos:
    outer_pos: P 
    inner_edge: EdgePos

def rec_edges(grid, subedges):
    outer = grid_edges(grid)

    res = {}
    for outer_pos, outer_edge in outer.items():
        rm = grid[outer_pos]
        for inner_edge in subedges[rm]:
            if inner_edge.dir == outer_edge.dir:
                res[RecPos(outer_pos, inner_edge)] = EdgePos(outer_edge.dir, outer_edge.indicies + inner_edge.indicies)
    return res

@cache
def distance_map(room_name, rec_level):
    print(f"{' '*(8-rec_level)}Room {room_name} level {rec_level} go:")

    if rec_level == 0:
        room = rooms[room_name][1]

        def adj(p):
            if room[p] == ".":
                for np in neighbours(p):
                    if room[p] == ".":
                        yield np 

        gr = FGraph(adj)

        edges = grid_edges(room)

        res = defaultdict(dict)

        for point, epos in edges.items():
            dists = gr.BFS(point).all_dists()
            for ex, dist in dists.items():
                if ex in edges and ex != point:
                    res[epos][edges[ex]] = dist

        print(f"{' '*(8-rec_level)}-Room {room_name} level {rec_level} dists sz {len(res)}")
        return res 

    room = rooms[room_name][0]
    #room.draw()

    subrooms = set(room.values())

    subdists = {sr: distance_map(sr, rec_level-1) for sr in subrooms}
    subedges = {sr: set(dists.keys()) for sr,dists in subdists.items()}

    edges = rec_edges(room, subedges)

    def adjrec(p: RecPos):
        res = {}
        for new_inner_edge, dist in subdists[room[p.outer_pos]].get(p.inner_edge, {}).items():
            res[RecPos(p.outer_pos, new_inner_edge)] = dist 

        n_outer = p.outer_pos + p.inner_edge.dir 
        if n_outer in room:
            n_edge = EdgePos(-p.inner_edge.dir, p.inner_edge.indicies)
            if n_edge in subedges[room[n_outer]]:
                np = RecPos(n_outer, n_edge)
                res[np] = 1 

        return res

    gr = FGraph(adjrec)

    res = defaultdict(dict)
    
    for point, epos in edges.items():
        dists = gr.dijkstra(point).all_dists()
        for ex, dist in dists.items():
            if ex in edges and ex != point:
                res[epos][edges[ex]] = dist

    print(f"{' '*(8-rec_level)}Room {room_name} level {rec_level} dists sz {len(res)}")
    return res 


final_dists = distance_map("T", 9)

def min_r(dists):
    return min(d for e,d in dists.items() if e.dir == Dirs.R)

ans = min(min_r(ds) for e,ds in final_dists.items() if e.dir == Dirs.L)

print("Part 1:", ans)

    

