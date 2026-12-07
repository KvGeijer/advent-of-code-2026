
from z3 import *
import json

with open("eqs.txt", "r") as f:
    eqs = [l.rstrip() for l in f.readlines()]

solver = Solver()
vars = dict()

def get_var(var):
    if var not in vars:
        vars[var] = RealVector(var, 2)
    return vars[var]
        
for line in eqs:
    s = line.split(" ")
    if  s[-2] == '-':
        v1 = get_var(s[0])
        v2 = get_var(s[2][2:])
        v3 = get_var(s[-1])
        solver.add([
            v1[i] == 2*v2[i] - v3[i]
            for i in range(2)
        ])
    elif '+' in line:
        v1 = get_var(s[0])
        v2 = get_var(s[2])
        c1, c2 = line.split("+ ")[-1][1:-1].split(', ')
        const = [RealVal(c1), RealVal(c2)]
        solver.add([
            v1[i] == v2[i] + const[i]
            for i in range(2)
        ])
    else:
        v1 = get_var(s[0])
        c1, c2 = line.split("= ")[-1][1:-1].split(', ')
        const = [RealVal(c1), RealVal(c2)]
        solver.add([
            v1[i] == const[i]
            for i in range(2)
        ])

solver.check()
m = solver.model()
print("{},{}".format(m.eval(get_var("X")[0]), m.eval(get_var("X")[1])))
