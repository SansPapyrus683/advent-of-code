import sys
from collections import defaultdict, deque

adj = defaultdict(list)
for line in sys.stdin:
    from_, to = line.strip().split("-")
    from_ = int(from_)
    for i in map(int, to.split(",")):
        adj[i].append(from_)
        adj[from_].append(i)


def dist(starts: list[int]) -> dict[int, int]:
    frontier = deque(starts)
    min_dist = {i: 0 for i in starts}
    while frontier:
        curr = frontier.popleft()
        for n in adj[curr]:
            if n not in min_dist:
                min_dist[n] = min_dist[curr] + 1
                frontier.append(n)
    return min_dist


corners = [i for i, n in adj.items() if len(n) == 2]
assert len(corners) == 4

min_dist = dist(corners)
max_dist = max(min_dist.values())
center = [i for i, d in min_dist.items() if d == max_dist][0]
print(f"man i hate these kinds of problems: {center}")

top_row = [corners[0], adj[corners[0]][0]]
while len(adj[top_row[-1]]) > 2:
    top_row.append(
        [i for i in adj[top_row[-1]] if len(adj[i]) < 4 and i != top_row[-2]][0]
    )

left_col = [corners[0], adj[corners[0]][1]]
while len(adj[left_col[-1]]) > 2:
    left_col.append(
        [i for i in adj[left_col[-1]] if len(adj[i]) < 4 and i != left_col[-2]][0]
    )

down_dist = dist(top_row)
right_dist = dist(left_col)
coords = {i: (down_dist[i], right_dist[i]) for i in adj}

print(f"position of 1: {coords[1]} (should be 47,30)")
print(f"position of 2: {coords[2]} (should be 29,59)")
print(f"position of 3: {coords[3]} (should be 56,35)")
print(f"position of 2026: {coords[2026]} - you figure out where this goes")
