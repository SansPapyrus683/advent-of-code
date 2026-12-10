"""
yeah, i genuinely can't think of a nice way to implement this
this is as best i can do
"""
import sys
from enum import Enum


class EdgeStatus(Enum):
    THRU = 0
    BLOCKED = 1
    IDK = 2


grid = [list(l.strip()) for l in sys.stdin]

# pad border with #s so i don't have to do bounds checking
grid = (
    [["#"] * (len(grid[0]) + 2)]
    + [["#"] + r + ["#"] for r in grid]
    + [["#"] * (len(grid[0]) + 2)]
)
row_num = len(grid)
col_num = len(grid[0])

adj = [[[] for _ in range(col_num)] for _ in range(col_num)]
edges = {}
idk = set()
for r in range(row_num - 1):
    for c in range(col_num - 1):
        # really inefficient, but it is what it is
        adj[r][c] = [
            ((r - 1, c), (r, c)),  # up
            ((r, c - 1), (r, c)),  # left
            ((r, c), (r + 1, c)),  # down
            ((r, c), (r, c + 1)),  # right
        ]

        me = grid[r][c]
        right = grid[r][c + 1]

        status = EdgeStatus.IDK
        if me in "FL-" or right in "7J-":
            status = EdgeStatus.THRU
        elif me in "#7J|" or right in "#FL|":
            status = EdgeStatus.BLOCKED
        edges[((r, c), (r, c + 1))] = status

        down = grid[r + 1][c]
        status = EdgeStatus.IDK
        if me in "7F|" or down in "LJ|":
            status = EdgeStatus.THRU
        elif me in "#LJ-" or down in "#7F-":
            status = EdgeStatus.BLOCKED
        edges[((r, c), (r + 1, c))] = status

        if grid[r][c] == ".":
            idk.add((r, c))

while True:
    figured = set()
    for r, c in idk:
        blocked = sum(edges[e] == EdgeStatus.BLOCKED for e in adj[r][c])
        if blocked == 2:
            for e in adj[r][c]:
                if edges[e] != EdgeStatus.BLOCKED:
                    edges[e] = EdgeStatus.THRU
            figured.add((r, c))

        thru = sum(edges[e] == EdgeStatus.THRU for e in adj[r][c])
        if thru == 2:
            for e in adj[r][c]:
                if edges[e] != EdgeStatus.THRU:
                    edges[e] = EdgeStatus.BLOCKED
            figured.add((r, c))

    if not figured:
        break
    idk = idk - figured

cost = {
    (): 0,  # blocked space
    (0, 1): 13,  # up & left
    (0, 2): 2,  # up & down
    (0, 3): 11,  # up & right
    (1, 2): 7,  # left & down
    (1, 3): 3,  # left & right
    (2, 3): 5,  # down & right
}
p1_total = 0
for r in range(1, row_num - 1):
    for c in range(1, col_num - 1):
        if any(edges[e] == EdgeStatus.IDK for e in adj[r][c]):
            continue

        inds = tuple(v for v, e in enumerate(adj[r][c]) if edges[e] == EdgeStatus.THRU)
        fac = 1 + (r - 1) + 1000 * (c - 1)
        p1_total += fac * cost[inds]

print(p1_total)
