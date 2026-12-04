import sys


def chunks(lst: list, n: int):
    """source: https://stackoverflow.com/questions/312443"""
    for i in range(0, len(lst), n):
        yield lst[i:i + n]


def min_cycle(s: str) -> int:
    for per in range(1, len(s)):
        groups = list(chunks(s, per))
        for j in range(per):
            at_pos = {g[j] for g in groups if j < len(g) and g[j] != "?"}
            if len(at_pos) > 1:
                break
        else:
            return per
    return len(s)



codes = [l.strip() for l in sys.stdin]

print(f"gg bro: {sum(map(min_cycle, codes))}")
print(f"had a bug that the samples didn't catch: {min_cycle(''.join(codes))}")
