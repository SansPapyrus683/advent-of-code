from itertools import permutations
from collections import Counter

POINTS = "roygbv"


def dist(dirs: str) -> int:
    pos = 0
    ret = 0
    for c in dirs:
        n_pos = POINTS.find(c)
        if n_pos > pos:
            ret += n_pos - pos
        else:
            ret += len(POINTS) - pos + n_pos
        pos = n_pos
    return ret


dirs = input().lower()
assert all(c in POINTS for c in dirs)

print(f"holy reading comprehension batman: {dist(dirs)}")

farthest = 0
freq = Counter(dirs)
for order in permutations(POINTS):
    # you can prolly do ts in o(1) but i don't get paid enough for that
    new_dirs = "".join(freq[c] * c for c in order)
    farthest = max(farthest, dist(new_dirs))

print(f"god i love proof by ac: {farthest}")
