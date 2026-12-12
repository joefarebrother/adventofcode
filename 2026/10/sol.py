from utils import *

mazes = mapl(Grid,inp_groups())

def path(maze: Grid):
    def adj(p):
        return neighbours(p) if maze[p] != "#" else []

    gr = FGraph(adj)

    tot = 0
    for s in maze.indices("S"):
        tot += gr.BFS(s).dist(lambda p: maze[p] == "@")

    return tot

print("Part 1:", math.prod(map(path, mazes)))

def path2(maze: Grid):
    def adj(p):
            return neighbours(p) if maze[p] != "#" else []

    def adj2(ps):
        for d in neighbours(0):
            res = frozenset(p+d if maze.get(p+d, "#") != "#" else p for p in ps)
            if len(res) == len(goals): # this bans robots to crash into each other... possible we need solid semantics
                 yield res 

    goals = frozenset(maze.indices("S"))
    individual_gr = FGraph(adj)
    goal_dists = {g:individual_gr.BFS(g).all_dists() for g in goals}
    nearest_g = {p: min(dists.get(p, math.inf) for dists in goal_dists.values()) for p in maze}
    def h(ps):
        return max(nearest_g[p] for p in ps)


    gr = FGraph(adj2).dist1()

    st = frozenset(maze.indices("@"))

    l = gr.astar(st, h).dist(goals)
    print(l)
    return l
 
print("Part 2:", math.prod(map(path2, mazes)))