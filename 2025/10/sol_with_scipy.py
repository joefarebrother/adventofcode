from utils import *
import scipy.optimize
import numpy as np

class Machine:
    lights: list 
    buttons: list 
    joltage: list 

    def __init__(self,row):
        printx(row)
        l, b, j = match(r"\[([\.#]*)\] (.*) (\{.*\})", row)
        self.lights = [c=='#' for c in l]
        self.buttons = [ints_in(sec) for sec in b.split("(")[1:]]
        self.joltage = ints_in(j)

    def presses(self):
        # part 1 stuff
        pass

    def press_jolt(self):
        rows = []
        for i, j in enumerate(self.joltage):
            eq = [int(i in bx) for bx in self.buttons()]
            rows.append(eq)
        A = np.array(rows)
        b = np.array(self.joltage)
        c = np.ones(len(self.buttons))

        res = scipy.optimize.milp(c, scipy.optimize.LinearConstraint(A,b,b), integrality=np.ones_like(c))

        print(res)
        return sum(res.x)
    
# i can't seem to actually run this as seems to be an issue with my scipy installation
        
ms = mapl(Machine, inp_readlines())
print("Part 2:", sum(m.press_jolt() for m in ms))