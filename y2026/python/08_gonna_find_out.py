ADD = 100000000000000

seed = input().split(":")[1].strip()
# why did he 1-index for this one problem specifically???
start = int(input().split(":")[1].strip()) - 1
len_ = int(input().split(":")[1].strip())

def get_pos(s: str, ind: int):
    if ind < len(seed):
        return seed[ind]

    lo = 1
    hi = ind
    while lo <= hi:
        mid = (lo + hi) // 2  # after step #mid

        after_len = len(seed) + mid * (mid + 1) // 2
        interval = (after_len - mid, after_len)

        if ind < interval[0]:
            hi = mid - 1
        elif ind >= interval[1]:
            lo = mid + 1
        else:
            # start at index mid-1 and return mid letters from there in reverse order
            delta = ind - interval[0]
            end = mid - 1 + (mid - 1)
            return get_pos(s, end - delta)
    raise ValueError("oh no")

p1_pw = "".join(get_pos(seed, i) for i in  range(start, start + len_))
p2_pw = "".join(get_pos(seed, i) for i in  range(ADD + start, ADD + start + len_))

print(f"w problem today: {p1_pw}")
print(f"esp after that awful day 7: {p2_pw}")
