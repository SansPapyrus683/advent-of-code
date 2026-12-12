import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from typing import Literal

ADD_FMT = re.compile(r"acc \+ ([+-]?\d+)")
SUB_FMT = re.compile(r"([+-]?\d+) - acc")


@dataclass
class Instruction:
    mul: int
    add: int
    cond: tuple[Literal["<", ">"], int] | None

    def raw(self, lo: int, hi: int) -> tuple[int, int]:
        if self.mul < 0:
            hi, lo = lo, hi
        return self.mul * lo + self.add, self.mul * hi + self.add

    def operate(self, lo: int, hi: int) -> list[tuple[int, int]]:
        if self.cond is None:
            return [self.raw(lo, hi)]

        ret = []
        if self.cond[0] == "<":
            if self.cond[1] <= lo:
                ret.append((lo, hi))
            elif self.cond[1] > hi:
                ret.append(self.raw(lo, hi))
            else:
                ret.extend([self.raw(lo, self.cond[1] - 1), (self.cond[1], hi)])

        elif self.cond[0] == ">":
            if self.cond[1] < lo:
                ret.append(self.raw(lo, hi))
            elif self.cond[1] >= hi:
                ret.append((lo, hi))
            else:
                ret.extend([(lo, self.cond[1]), self.raw(self.cond[1] + 1, hi)])

        return ret


instrs = []
for instr in sys.stdin:
    instr = instr.strip().removeprefix("acc = ")

    cond = None
    if "if" in instr:
        instr, cond = instr.split("if")
        cond = cond.strip().removeprefix("acc").strip()
        bar, thresh = cond.split()
        cond = bar, int(thresh)

    if (res := ADD_FMT.match(instr)) is not None:
        instrs.append(Instruction(1, int(res.group(1)), cond))
    elif (res := SUB_FMT.match(instr)) is not None:
        instrs.append(Instruction(-1, int(res.group(1)), cond))


p1_ans = 2026, 2026
for i in instrs:
    p1_ans = i.operate(*p1_ans)[0]
print(f"thank god today was good: {p1_ans[0]}")

# i could wrangle with +/- inf to make this truly general but whatever
ranges = [(-10 ** 20, 10 ** 20, 1)]
for i in instrs:
    deltas = defaultdict(int)
    for prev_lo, prev_hi, freq in ranges:
        for lo, hi in i.operate(prev_lo, prev_hi):
            deltas[lo] += freq
            deltas[hi + 1] -= freq

    ranges = []
    curr_freq = 0
    last_pt = None
    for pt, change in sorted(deltas.items()):
        if curr_freq > 0:
            ranges.append((last_pt, pt - 1, curr_freq))

        curr_freq += change
        last_pt = pt


p2_ans = 0
# i think given my merging algo only 1 interval has 2026. oh well
for lo, hi, freq in ranges:
    p2_ans += freq * (lo <= 2026 <= hi)
print(f"idt i could've taken another day of bs: {p2_ans}")
