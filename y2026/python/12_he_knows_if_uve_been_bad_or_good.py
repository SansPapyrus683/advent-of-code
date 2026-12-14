import sys
import re
from enum import Enum
from functools import cache
from heapq import *


class Side(Enum):
    LEFT = 0
    RIGHT = 1
    TOP = 2
    BOT = 3

    def coords(self, rows: int, cols: int) -> tuple[int, int]:
        match self:
            case self.LEFT:
                return rows // 2, 0
            case self.RIGHT:
                return rows // 2, cols - 1
            case self.TOP:
                return 0, cols // 2
            case self.BOT:
                return rows - 1, cols // 2

    def goto(self) -> tuple[Side, int, int]:
        match self:
            case self.LEFT:
                return self.RIGHT, 0, -1
            case self.RIGHT:
                return self.LEFT, 0, 1
            case self.TOP:
                return self.BOT, -1, 0
            case self.BOT:
                return self.TOP, 1, 0

    def __lt__(self, other: Side):
        return self.value < other.value


def neighbors(r: int, c: int, r_max: int, c_max: int) -> list[tuple[int, int]]:
    return [
        p
        for p in [
            (r + 1, c),
            (r - 1, c),
            (r, c + 1),
            (r, c - 1),
        ]
        if 0 <= p[0] < r_max and 0 <= p[1] < c_max
    ]


ROOM_FMT = re.compile(r"Room \"(.)\"")

recursive = {}
base = {}
while True:
    room = sys.stdin.readline()
    if (match := ROOM_FMT.match(room)) is None:
        break
    id_ = match.group(1)

    sys.stdin.readline()
    recursive[id_] = []
    while line := sys.stdin.readline().strip():
        recursive[id_].append(line)

    base[id_] = []
    while line := sys.stdin.readline().strip():
        base[id_].append(line.strip())
    sys.stdin.readline()


@cache
def exits(room: int, level: int, side: Side) -> dict[Side, int]:
    grid = recursive[room]
    row_num, col_num = len(grid), len(grid[0])
    start = (*side.coords(row_num, col_num), side)
    dist = {start: 0}
    frontier = [(0, start)]
    while frontier:
        cost, curr = heappop(frontier)
        if cost != dist[curr]:
            continue

        n_states = []
        if level == 0:
            if base[room][curr[0]][curr[1]] == ".":
                n_states = [(cost, (curr[0], curr[1], s)) for s in Side]
        else:
            for s, d in exits(grid[curr[0]][curr[1]], level - 1, curr[2]).items():
                n_states.append((cost + d, (curr[0], curr[1], s)))
        o_side, dr, dc = curr[2].goto()
        if 0 <= curr[0] + dr < row_num and 0 <= curr[1] + dc < col_num:
            n_states.append((cost + 1, (curr[0] + dr, curr[1] + dc, o_side)))

        for n_cost, n in n_states:
            if n not in dist or n_cost < dist[n]:
                dist[n] = n_cost
                heappush(frontier, (n_cost, n))

    ret = {}
    for s in Side:
        r, c = s.coords(row_num, col_num)
        if dist.get((r, c, s), float("inf")) != float("inf"):
            ret[s] = dist[(r, c, s)]
    return ret


ans = exits("T", 9, Side.LEFT)[Side.RIGHT]
print(f"abysmal final problem today: {ans}")
