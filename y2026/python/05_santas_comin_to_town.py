from collections.abc import Callable

START = 0
P2_MAX_DIGITS = 4


def parse(s: str) -> Callable[[int], int] | None:
    if s.isdigit():
        return lambda d: d * 10 + int(s)
    elif s[0] == "*":
        return lambda d: d * int(s[1:])
    elif s[0] == "/":
        return lambda d: d // int(s[1:])
    elif len(s) == 4 and s[1:3] == "->" and s[0].isdigit() and s[3].isdigit():
        return lambda d: int(str(d).replace(s[0], s[3]))
    elif s == "oct":
        return lambda d: int(oct(d)[2:])
    elif s == "bksp":
        return lambda d: d // 10
    print(s)
    return None


buttons = [parse(b[1:-1]) for b in input().split()]
assert None not in buttons

p1_vals = {START}
for i in buttons:
    p1_vals.add(i(START))
    for j in buttons:
        p1_vals.add(i(j(START)))
        for k in buttons:
            p1_vals.add(i(j(k(START))))

print(f"manually inputting my puzzle input was faster lol: {sum(p1_vals)}")

visited = {START}
frontier = [START]
while frontier:
    curr = frontier.pop()
    for b in buttons:
        next_ = b(curr)
        if next_ < 10 ** P2_MAX_DIGITS and next_ not in visited:
            visited.add(next_)
            frontier.append(next_)

print(f"w puzzle regardless imo: {sum(visited)}")
