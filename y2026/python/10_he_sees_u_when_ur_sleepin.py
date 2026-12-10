import sys
from collections import deque
from heapq import *


def add(tup1: tuple[int, int], tup2: tuple[int, int]) -> tuple[int, int]:
    return tup1[0] + tup2[0], tup1[1] + tup2[1]


DIRS = [(-1, 0), (0, 1),  (1, 0), (0, -1)]

grids = [g.split() for g in sys.stdin.read().split("\n\n")]

p1_prod = 1
p2_prod = 1
for g in grids:
    robots = []
    shelters = []
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] == "@":
                robots.append((r, c))
            elif g[r][c] == "S":
                shelters.append((r, c))

    frontier = deque(shelters)
    # array with distance to closest shelter
    s_dist = [[float("inf") for _ in range(len(g[0]))] for _ in range(len(g))]
    for r, c in shelters:
        s_dist[r][c] = 0
    while frontier:
        curr = frontier.popleft()
        curr_cost = s_dist[curr[0]][curr[1]]
        for d in DIRS:
            nr, nc = add(curr, d)
            if curr_cost + 1 < s_dist[nr][nc] and g[nr][nc] != "#":
                s_dist[nr][nc] = curr_cost + 1
                frontier.append((nr, nc))

    p1_prod *= sum(s_dist[r][c] for r, c in robots)

    start = tuple(sorted(robots))
    frontier = [(0, 0, start)]  # heuristic + true cost, true cost
    min_dist = {start: 0}
    while frontier:
        _, cost, curr = heappop(frontier)
        if cost != min_dist[curr]:
            continue

        if all(g[r[0]][r[1]] == "S" for r in curr):
            p2_prod *= cost
            break

        n_states = []
        for d in DIRS:
            next_up = []
            farthest = 0
            for r in curr:
                nr, nc = add(r, d)
                nr, nc = (nr, nc) if g[nr][nc] != "#" else r
                farthest = max(farthest, s_dist[nr][nc])
                next_up.append((nr, nc))
            next_up = tuple(sorted(next_up))
            n_states.append((farthest, cost + 1, next_up))

        for farthest, n_cost, n in n_states:
            if n not in min_dist or n_cost < min_dist[n]:
                min_dist[n] = n_cost
                heappush(frontier, (n_cost + farthest, n_cost, n))

print(f"p1 was fine: {p1_prod}")
print(f"but all heuristic problems should go die in a ditch: {p2_prod}")
