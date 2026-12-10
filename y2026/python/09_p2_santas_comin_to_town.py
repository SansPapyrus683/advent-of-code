"""
a TON of this code is copied directly from part 1
since part 2 has you like enhance the fill-in algorithm
idk how to do it elegantly in just one file, so i just made it two
"""
import sys
from enum import Enum


class DisjointSets:
    """sauce: https://usaco.guide/gold/dsu?lang=py#implementation"""
    def __init__(self, size: int) -> None:
        self.parents = [i for i in range(size)]
        self.sizes = [1 for _ in range(size)]

    def find(self, x: int) -> int:
        if self.parents[x] == x:
            return x
        self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def unite(self, x: int, y: int) -> bool:
        x_root = self.find(x)
        y_root = self.find(y)
        if x_root == y_root:
            return False

        if self.sizes[x_root] < self.sizes[y_root]:
            x_root, y_root = y_root, x_root

        self.parents[y_root] = x_root
        self.sizes[x_root] += self.sizes[y_root]
        return True

    def tgt(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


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

dsu = DisjointSets(row_num * col_num)
pos = lambda r, c: r * row_num + c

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
            dsu.unite(pos(r, c), pos(r, c + 1))
        elif me in "#7J|" or right in "#FL|":
            status = EdgeStatus.BLOCKED
        edges[((r, c), (r, c + 1))] = status

        down = grid[r + 1][c]
        status = EdgeStatus.IDK
        if me in "7F|" or down in "LJ|":
            status = EdgeStatus.THRU
            dsu.unite(pos(r, c), pos(r + 1, c))
        elif me in "#LJ-" or down in "#7F-":
            status = EdgeStatus.BLOCKED
        edges[((r, c), (r + 1, c))] = status

        if grid[r][c] == ".":
            idk.add((r, c))

while idk:
    figured = set()
    for r, c in idk:
        blocked = sum(edges[e] == EdgeStatus.BLOCKED for e in adj[r][c])
        for e in adj[r][c]:
            linked = dsu.tgt(pos(*e[0]), pos(*e[1]))
            if edges[e] == EdgeStatus.IDK and linked and blocked < 2:
                edges[e] = EdgeStatus.BLOCKED

        blocked = sum(edges[e] == EdgeStatus.BLOCKED for e in adj[r][c])
        if blocked == 2:
            for e in adj[r][c]:
                if edges[e] != EdgeStatus.BLOCKED:
                    dsu.unite(pos(*e[0]), pos(*e[1]))
                    edges[e] = EdgeStatus.THRU

            figured.add((r, c))

        thru = sum(edges[e] == EdgeStatus.THRU for e in adj[r][c])
        if thru == 2:
            for e in adj[r][c]:
                if edges[e] != EdgeStatus.THRU:
                    edges[e] = EdgeStatus.BLOCKED

            figured.add((r, c))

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
