import re
import sys
from collections import defaultdict

import cvxpy as cp

POS_FMT = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
DELTA_FMT = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
BETWEEN_FMT = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

pos = defaultdict(lambda: cp.Variable(2))
constraints = []
for line in sys.stdin:
    if (match := POS_FMT.match(line)) is not None:
        name, x, y = match.groups()
        constraints.append(pos[name] == [int(x), int(y)])

    elif (match := DELTA_FMT.match(line)) is not None:
        end, x, y, start = match.groups()
        constraints.append(pos[end] - pos[start] == [int(x), int(y)])

    elif (match := BETWEEN_FMT.match(line)) is not None:
        mid, a, b = match.groups()
        constraints.append(2 * pos[mid] == pos[a] + pos[b])

prob = cp.Problem(cp.Minimize(0), constraints)
prob.solve()

shovel = [int(i) for i in pos["SHOVEL"].value]
x = [int(i) for i in pos["X"].value]

print(f"man screw this problem: {shovel[0]},{shovel[1]}")
print(f"i shouldn't have to pull out cvxpy to do puzzles like these: {x[0]},{x[1]}")
