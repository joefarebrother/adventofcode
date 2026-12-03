from utils import *

nums = mapl(int, inp_readlines())

cs = Counter(nums)


top3 = sorted(set(nums), key=lambda n: cs[n])[-3:]
bot3 = sorted(set(nums), key=lambda n: cs[n])[:3]

print("Part 1:", math.prod(top3))
print("Part 2:", math.prod(bot3))