from utils.utils import read_file
from collections import defaultdict
from functools import reduce

def part_1():
    data = read_file(1, False)

    d = defaultdict(int)
    for id in data:
        d[id] += 1
    
    s = [int(x[0]) for x in sorted(d.items(), key=lambda kv: kv[1], reverse=True)][:3]
    result = reduce(lambda a, b: a * b, s, 1)

    return result

def part_2():
    data = read_file(1, False)

    d = defaultdict(int)
    for id in data:
        d[id] += 1
    
    s = [int(x[0]) for x in sorted(d.items(), key=lambda kv: kv[1])][:3]
    result = reduce(lambda a, b: a * b, s, 1)

    return result

print('part 1: ', part_1())

print('part 2: ', part_2())
