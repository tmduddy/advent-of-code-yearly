from utils.utils import read_file
from collections import Counter, defaultdict


def part_1():
    data = read_file(2, False)
    prog = data[0]

    colors = "roygbv"

    d_map = dict()
    for i, c in enumerate(colors):
        r = colors[i:] + colors[:i]
        d = {k: j if k != c else 6 for j, k in enumerate(r)}
        d_map[r[0]] = d

    d = 0
    cur = "r"
    for step in prog:
        d += d_map[cur][step]
        cur = step

    return d


def part_2():
    data = read_file(2, False)
    prog = data[0]
    cntr = Counter(prog)

    colors = "roygbv"
    max_d = "rvbgyo"

    d_map = dict()
    for i, c in enumerate(colors):
        r = colors[i:] + colors[:i]
        d = {k: j if k != c else 6 for j, k in enumerate(r)}
        d_map[r[0]] = d

    prog_sort = ""
    for ch in max_d:
        prog_sort += ch * cntr[ch]

    d = 0
    cur = "r"
    for step in prog_sort:
        d += d_map[cur][step]
        cur = step

    return d


print("part 1: ", part_1())
print("part 2: ", part_2())
