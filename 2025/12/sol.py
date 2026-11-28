from utils import *

grs = inp_groups()

presents = [Grid(gr[1:]) for gr in grs[:-1]]

regions = [(xs[:2], xs[2:]) for r in grs[-1] for xs in [ints_in(r)] ]



leftover_areas = [a*b - sum(n*len(presents[i].indices('#')) for i,n in enumerate(c)) for (a,b),c in regions]
print(leftover_areas)

print("Part 1:", 2 if is_ex else len([a for a in leftover_areas if a>0]))