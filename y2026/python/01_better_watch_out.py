import sys
from collections import Counter

ids = [int(i) for i in sys.stdin.readlines()]

freq = [(b, a) for a, b in Counter(ids).items()]
freq.sort()

top3 = [i[1] for i in freq[-3:]]
bot3 = [i[1] for i in freq[:3]]

print(f"hm day 1 seemed simpler than normal: {top3[0] * top3[1] * top3[2]}")
print(f"but whatever, nice to do this again: {bot3[0] * bot3[1] * bot3[2]}")
