from utils import *

(s, pws, pwl) = inp_readlines()

seed = s.split(" ")[1]
pw_start = ints_in(pws)[0]
pw_len = ints_in(pwl)[0]

def tri(n):
    return n * (n+1) // 2

@cache
def get_char(pos):
    print(pos)
    if pos < len(seed):
        return seed[pos]

    # step = 1 
    # off = 0

    # while not (0 <= pos-len(seed)-off < step):
    #     off += step 
    #     step += 1 

    step = bin_search(0, None, lambda step: tri(step-1) <= pos-len(seed))
    off = tri(step-1)

    i = step-1 - (pos-len(seed)-off)

    return get_char(step-1+i)

def get_str(start, l):
    return "".join(map(get_char, range(start-1, start-1+l)))

print("Part 1:", get_str(pw_start, pw_len))
print("Part 2:", get_str(pw_start + 100000000000000, pw_len))