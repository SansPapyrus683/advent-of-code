import sys
import numpy as np
import numpy.typing as npt


def cond_index(grid: npt.Array2D[bool], r: int, c: int) -> bool:
    if 0 <= r < len(grid) and 0 <= c < len(grid[r]):
        return grid[r][c]
    return False


grid = []
for r in sys.stdin:
    grid.append([c == "#" for c in r])
grid = np.array(grid, dtype=bool)

trees = np.argwhere(grid)

ortho_sq = 0
all_sq = 0
for i in range(len(trees)):
    r1, c1 = trees[i]
    for j in range(i + 1, len(trees)):
        r2, c2 = trees[j]
        if not (r2 >= r1 and c2 > c1):
            continue

        dr, dc = r2 - r1, c2 - c1
        bl = r1 + dc, c1 - dr  # "bottom left"
        br = r1 + dr + dc, c1 + dc - dr  # "bottom right"
        if not (cond_index(grid, *bl) and cond_index(grid, *br)):
            continue

        ortho_sq += dr == 0
        all_sq += 1

print(f"man i missed first place by one (1) second on my club lb: {ortho_sq}")
print(f"i blame doing aoc in a food truck line tbh: {all_sq}")
